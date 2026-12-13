"""Illustrative comparisons for the method figure: the same query scored against its own reference and against an
unrelated one.

  python -m tsad.analysis.examples

Draws samples from the prior the checkpoint in `study.examples.checkpoint` was trained on (seed `study.examples.seed`):
`n` queries with exactly one intervention and `n` queries without any. Each is scored with its own reference and with
the reference of the next sample mapped to its own reference's mean and spread, so only the content of the reference
differs (as in the validation of tsad.train). Runs the model on the CPU (a few hundred windows). Writes
results/analysis/examples.{json,md}; the full series are kept for the samples named
in `study.examples.show` only (the ones the method figure draws), summaries for all.
"""
import argparse

import torch
from sklearn.metrics import average_precision_score

from .. import cache, cli
from ..synth import prior
from ..train import build_model
from . import _output


def compute(config) -> dict:
    spec = config["study"]["examples"]
    ckpt = torch.load(cache.ROOT / spec["checkpoint"], map_location="cpu", weights_only=True)
    model = build_model(ckpt["config"]).eval()
    model.load_state_dict(ckpt["model"])
    base = {**config["prior"], **ckpt["config"]["prior"]}   # settings added after the run keep their (inactive) defaults
    kinds = {"anomalous": dict(base, p_swap=0.0, n_anomaly_probs=[0.0, 1.0, 0.0], p_outliers=0.0),
             "normal": dict(base, p_swap=0.0, n_anomaly_probs=[1.0, 0.0, 0.0], p_outliers=0.0)}
    out = {}
    for kind, p in kinds.items():
        refs, queries, labels = prior.batch([spec["seed"], len(out)], p, spec["n"])
        ref = torch.from_numpy(refs)
        other = ref.roll(1, dims=0)
        stats = lambda x: (x.mean(dim=(1, 2), keepdim=True), x.flatten(1).std(dim=1)[:, None, None])
        (m_o, s_o), (m_r, s_r) = stats(other), stats(ref)
        other = (other - m_o) / (s_o + 1e-6) * s_r + m_r
        with torch.no_grad():
            own = torch.sigmoid(model(ref, torch.from_numpy(queries))).numpy()
            unrelated = torch.sigmoid(model(other, torch.from_numpy(queries))).numpy()
        mean, std = refs.mean(axis=(1, 2)), refs.reshape(len(refs), -1).std(axis=1)
        z = lambda x, i: ((x - mean[i]) / (std[i] + 1e-6)).round(4).tolist()   # in units of the reference
        full = lambda i: {"reference": z(refs[i, 0], i), "unrelated_reference": z(other[i, 0].numpy(), i), "query": z(queries[i], i),
                          "label": labels[i].astype(int).tolist(), "p_own": own[i].round(4).tolist(),
                          "p_unrelated": unrelated[i].round(4).tolist()}
        out[kind] = {"shown": {"index": spec["show"][kind], **full(spec["show"][kind])},
                     "mean_p_own": float(own.mean()), "mean_p_unrelated": float(unrelated.mean()),
                     "samples": [{"label_fraction": float(labels[i].mean()), "mean_p_own": float(own[i].mean()),
                                  "mean_p_unrelated": float(unrelated[i].mean())} for i in range(spec["n"])]}
        if kind == "anomalous":
            out["ap"] = {"n": spec["n"], "own": float(average_precision_score(labels.flatten(), own.flatten())),
                         "unrelated": float(average_precision_score(labels.flatten(), unrelated.flatten()))}
    return {"checkpoint": spec["checkpoint"], "seed": spec["seed"], "unit": "probability; series in reference standard deviations", **out}


def render(r):
    print("# Example comparisons: own reference against an unrelated reference\n")
    print(f"Checkpoint {r['checkpoint']}, prior seed {r['seed']}. Mean anomaly probability of each query.\n")
    print("| Kind | Sample | Labelled fraction | Mean p, own reference | Mean p, unrelated reference |")
    print("|---|---|---|---|---|")
    for kind in ("anomalous", "normal"):
        for i, x in enumerate(r[kind]["samples"]):
            print(f"| {kind} | {i} | {x['label_fraction']:.3f} | {x['mean_p_own']:.3f} | {x['mean_p_unrelated']:.3f} |")
    print(f"\nPoint-level average precision on the {r['ap']['n']} anomalous samples: own reference {r['ap']['own']:.3f}, "
          f"unrelated reference {r['ap']['unrelated']:.3f}.")


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--set", dest="overrides", action="append", default=[])
    config = cli.load_config(overrides=parser.parse_args().overrides)
    _output.save("examples", compute(config), render, fenced=False)


if __name__ == "__main__":
    main()
