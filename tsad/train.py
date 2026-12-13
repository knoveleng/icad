"""Train an in-context detector on the synthetic prior (and, with corpus.p_real > 0, on real series with injected
anomalies), under a wall-clock budget (budget_minutes) or, when budget_steps is set, a step budget, which keeps
runs comparable when the GPU is shared.

  python -m tsad.train --set train.name=p1_base --set train.budget_minutes=20

Data are generated on the fly by CPU workers; no sample is seen twice. The run directory cache/train/<name>/
holds the checkpoint, the fully resolved config and a metrics log. A name is bound to one configuration: reusing
it with different prior/model/train settings is an error.

With `train.distill.teachers` (names of finished runs), the target is the teachers' mean probability mixed with
the labels by `train.distill.weight` (1 = teachers only): one model trained towards an average of several.
"""
import argparse
import json
import math
import time

import numpy as np
import torch
import torch.nn.functional as F
from sklearn.metrics import average_precision_score

from . import cache, cli
from .model import InContextDetector, count_parameters
from .synth import corpus, prior


class PriorStream(torch.utils.data.IterableDataset):
    def __init__(self, config, batch_size, seed):
        self.config, self.batch_size, self.seed = config, batch_size, seed

    def __iter__(self):
        info = torch.utils.data.get_worker_info()
        worker = info.id if info else 0
        real = corpus.Corpus(self.config) if self.config["corpus"]["p_real"] > 0 else None  # opened per worker
        for i in range(10**12):
            yield tuple(map(torch.from_numpy, corpus.batch([self.seed, worker, i], self.config, self.batch_size, real)))


def build_model(config) -> InContextDetector:
    m, p = config["model"], config["prior"]
    return InContextDetector(m["patch"], m["d_model"], m["n_layers"], m["n_heads"], m["d_ff"], m["dropout"],
                             max_tokens=max(p["ref_len"], p["query_len"]) // m["patch"],
                             use_reference=m["use_reference"],
                             self_view=m.get("self_view", False))  # checkpoints before pilot 17 predate self_view


def load_teachers(config, device) -> list:
    """The finished runs in train.distill.teachers, frozen. They must read the same window shapes as the run."""
    teachers = []
    for name in config["train"]["distill"]["teachers"]:
        ckpt = torch.load(cache.CACHE / "train" / name / "ckpt.pt", map_location=device, weights_only=True)
        same = all(ckpt["config"]["prior"][k] == config["prior"][k] for k in ("ref_len", "query_len", "n_refs"))
        if not same:
            raise SystemExit(f"teacher {name} was trained with other window shapes")
        m = build_model(ckpt["config"]).to(device).eval()
        m.load_state_dict(ckpt["model"])
        teachers.append(m.requires_grad_(False))
    return teachers


@torch.no_grad()
def validate(model, val, device, val_real=None):
    """Point-level average precision on a fixed synthetic validation set: overall, and with the reference
    replaced by an unrelated one (a detector that ignores its reference loses nothing there). `ap_real` is the
    same on a fixed set of corpus samples, when the run uses the corpus."""
    model.eval()
    out = {}
    if val_real is not None:
        ref, query, labels = (torch.from_numpy(a).to(device) for a in val_real)
        with torch.autocast("cuda", dtype=torch.bfloat16):
            logits = torch.cat([model(ref[i:i + 512], query[i:i + 512]) for i in range(0, len(query), 512)])
        out["ap_real"] = float(average_precision_score(labels.flatten().cpu().numpy(), logits.float().flatten().cpu().numpy()))
    ref, query, labels = (torch.from_numpy(a).to(device) for a in val)
    # the unrelated reference is mapped to the true one's mean and scale, so only its content differs
    stats = lambda x: (x.mean(dim=(1, 2), keepdim=True), x.flatten(1).std(dim=1)[:, None, None])
    other = ref.roll(1, dims=0)
    (m_other, s_other), (m_ref, s_ref) = stats(other), stats(ref)
    other = (other - m_other) / (s_other + 1e-6) * s_ref + m_ref
    for name, r in (("ap", ref), ("ap_shuffled_ref", other)):
        with torch.autocast("cuda", dtype=torch.bfloat16):
            logits = torch.cat([model(r[i:i + 512], query[i:i + 512]) for i in range(0, len(query), 512)])
        out[name] = float(average_precision_score(labels.flatten().cpu().numpy(), logits.float().flatten().cpu().numpy()))
    model.train()
    return out


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--set", dest="overrides", action="append", default=[])
    args = parser.parse_args()
    config = cli.load_config(overrides=args.overrides)
    t = config["train"]
    run_dir = cache.CACHE / "train" / t["name"]
    resolved = {k: config[k] for k in ("prior", "corpus", "model", "train")}
    config_path = run_dir / "run_config.json"
    if config_path.exists() and json.loads(config_path.read_text()) != json.loads(json.dumps(resolved)):
        raise SystemExit(f"{run_dir} was trained with a different configuration; choose another train.name")
    if (run_dir / "ckpt.pt").exists():
        raise SystemExit(f"{run_dir}/ckpt.pt exists; this run is done")
    run_dir.mkdir(parents=True, exist_ok=True)
    config_path.write_text(json.dumps(resolved, indent=2, sort_keys=True))

    torch.manual_seed(t["seed"])
    device = "cuda"
    model = build_model(config).to(device)
    n_params = count_parameters(model)
    opt = torch.optim.AdamW(model.parameters(), lr=t["lr"], weight_decay=t["weight_decay"])
    teachers, soft_weight = load_teachers(config, device), t["distill"]["weight"]
    loader = torch.utils.data.DataLoader(PriorStream(config, t["batch_size"], t["seed"]), batch_size=None,
                                         num_workers=t["data_workers"], prefetch_factor=4, persistent_workers=True)
    val = prior.batch([t["seed"], 10**6], config["prior"], t["val_samples"])
    real = corpus.Corpus(config) if config["corpus"]["p_real"] > 0 else None
    val_real = corpus.batch([t["seed"], 10**6 + 1], config, t["val_samples"], real, p_real=1.0) if real else None
    budget, budget_steps, log = t["budget_minutes"] * 60, t["budget_steps"], open(run_dir / "log.jsonl", "a")
    said = f"{budget_steps} steps" if budget_steps else f"{t['budget_minutes']} min"
    print(f"{t['name']}: {n_params / 1e6:.2f}M parameters, budget {said}", flush=True)

    start, step, running = time.perf_counter(), 0, 0.0
    torch.cuda.reset_peak_memory_stats()
    for ref, query, labels in loader:
        elapsed = time.perf_counter() - start
        progress = step / budget_steps if budget_steps else elapsed / budget
        if progress >= 1:
            break
        # warm-up, then cosine decay over the budget
        lr = t["lr"] * min(1.0, (step + 1) / t["warmup_steps"]) * (0.5 * (1 + math.cos(math.pi * progress)))
        for group in opt.param_groups:
            group["lr"] = lr
        ref, query, labels = ref.to(device, non_blocking=True), query.to(device, non_blocking=True), labels.to(device)
        with torch.autocast("cuda", dtype=torch.bfloat16):
            logits = model(ref, query)
        target = labels
        if teachers:
            with torch.no_grad(), torch.autocast("cuda", dtype=torch.bfloat16):
                soft = torch.stack([torch.sigmoid(m(ref, query).float()) for m in teachers]).mean(0)
            target = soft_weight * soft + (1 - soft_weight) * labels
        loss = F.binary_cross_entropy_with_logits(logits.float(), target)
        opt.zero_grad(set_to_none=True)
        loss.backward()
        torch.nn.utils.clip_grad_norm_(model.parameters(), t["grad_clip"])
        opt.step()
        running += loss.item() if step % 20 == 0 else 0.0
        step += 1
        if step % t["log_every"] == 0:
            row = {"step": step, "minutes": elapsed / 60, "loss": running / (t["log_every"] / 20), "lr": lr,
                   "samples": step * t["batch_size"], **validate(model, val, device, val_real)}
            running = 0.0
            log.write(json.dumps(row) + "\n")
            log.flush()
            print(json.dumps({k: round(v, 4) if isinstance(v, float) else v for k, v in row.items()}), flush=True)

    seconds = time.perf_counter() - start
    final = {"steps": step, "samples": step * t["batch_size"],
             "points": step * t["batch_size"] * (config["prior"]["n_refs"] * config["prior"]["ref_len"]
                                                 + config["prior"]["query_len"]),
             "gpu_hours": seconds / 3600, "n_params": n_params,
             "peak_gpu_mb": torch.cuda.max_memory_allocated() / 2**20,
             "device": torch.cuda.get_device_name(0), "corpus_digest": real.digest if real else None,
             **validate(model, val, device, val_real)}
    torch.save({"model": model.state_dict(), "config": resolved, "final": final}, run_dir / "ckpt.pt")
    (run_dir / "final.json").write_text(json.dumps(final, indent=2))
    print("final", json.dumps(final), flush=True)


if __name__ == "__main__":
    main()
