"""The single entry point: one invocation = one detector on one split of one track.

  python -m tsad.cli score      run the detector on every series of the split (cached per series)
  python -m tsad.cli evaluate   compute TSB-AD metrics from cached scores only; never runs a detector
  python -m tsad.cli run        score, then evaluate
  python -m tsad.cli show-config

--set dotted.path=value is the only override mechanism. Loops over detectors live in scripts/.

What re-runs what: a new detector or parameter re-runs `score` for that detector only; a metric setting re-runs
`evaluate` only; analyses (tsad/analysis) read the metric cache and re-run nothing.
"""
import argparse
import multiprocessing
import os
import random
import sys
import time
from concurrent.futures import ProcessPoolExecutor, as_completed
from concurrent.futures.process import BrokenProcessPool
from pathlib import Path

import numpy as np
import yaml

from . import cache, data, detector

CONFIG = cache.ROOT / "config/default.yaml"


def load_config(path=CONFIG, overrides=()) -> dict:
    config = yaml.safe_load(Path(path).read_text())
    for item in overrides:
        dotted, _, value = item.partition("=")
        keys = dotted.split(".")
        node = config
        for k in keys[:-1]:
            node = node.setdefault(k, {})
        node[keys[-1]] = yaml.safe_load(value)  # "0.25" -> 0.25, "true" -> True, "[1, 2]" -> [1, 2]
    return config


# --- cache keys: exactly the inputs that affect each stage ---------------------------------------------------

def score_key(config, detector_id, resolved_params, series_digest, region) -> str:
    return cache.key("score", detector=config["detectors"][detector_id]["name"], params=resolved_params,
                     series=series_digest, region=region, seed=config["run"]["seed"])


def fixed_window(config, track):
    """The track's fixed VUS window, or None where it is estimated per series (TSB-AD)."""
    return config["resources"]["tracks"].get(track, {}).get("sliding_window")


def metrics_key(config, s_key, track=None) -> str:
    window = fixed_window(config, track)  # enters the key only where a track fixes it, so TSB-AD keys are unchanged
    extra = {} if window is None else {"sliding_window": window}
    return cache.key("metrics", score=s_key, metrics=config["metrics"],
                     tsb_ad_commit=config["resources"]["tsb_ad"]["commit"], **extra)


# --- stage: score ----------------------------------------------------------------------------------------------

def _seed(seed):
    import torch
    random.seed(seed)
    np.random.seed(seed)
    torch.manual_seed(seed)
    torch.cuda.manual_seed_all(seed)


def _score_one(config, detector_id, track, name, use_gpu):
    """Run the detector on one series and cache the result. Returns (name, status, seconds)."""
    run = config["run"]
    det, params = detector.build(config, detector_id, track)
    series = data.load(config, track, name, run["region"])
    k = score_key(config, detector_id, params, series.digest, run["region"])
    if cache.has_score(k):
        return name, "cached", 0.0
    _seed(run["seed"])
    if use_gpu:
        import torch
        torch.cuda.reset_peak_memory_stats()
    t0 = time.perf_counter()
    score = np.asarray(det.score(series.data, series.train_len, params), dtype=float).ravel()
    if use_gpu:
        torch.cuda.synchronize()
    seconds = time.perf_counter() - t0
    if len(score) != len(series.label):
        raise ValueError(f"score length {len(score)} != series length {len(series.label)}")
    if not np.isfinite(score).all():
        raise ValueError("score contains NaN or inf")
    info = {"series": name, "detector_id": detector_id, "params": params, "region": run["region"],
            "seconds": seconds, "n_points": int(len(score)), "n_channels": int(series.data.shape[1]),
            "workers": 1 if use_gpu else run["workers"], "threads_per_worker": run["threads_per_worker"],
            "peak_gpu_mb": torch.cuda.max_memory_allocated() / 2**20 if use_gpu else None,
            "device": torch.cuda.get_device_name(0) if use_gpu else "cpu"}
    cache.save_score(k, score, info)
    return name, "ran", seconds


def _map_series(fn, config, names, workers, *args):
    """Apply fn(config, ..., name, ...) over series, in processes when workers > 1. Failures are reported and
    leave no cache entry; the run continues."""
    failed, t0, done = [], time.perf_counter(), 0

    def report(name, outcome):
        nonlocal done
        done += 1
        print(f"[{done}/{len(names)}] {name}: {outcome}  ({time.perf_counter() - t0:.0f}s elapsed)", flush=True)

    if workers <= 1:
        for name in names:
            try:
                _, status, seconds = fn(config, name, *args)
                report(name, f"{status} {seconds:.1f}s")
            except Exception as e:  # one bad series must not lose the rest of a long run
                failed.append(name)
                report(name, f"FAILED {type(e).__name__}: {e}")
    else:
        # spawn: workers import numeric libraries fresh, so the thread limits set in main() apply
        context, orphaned = multiprocessing.get_context("spawn"), []
        with ProcessPoolExecutor(max_workers=workers, mp_context=context) as pool:
            futures = {pool.submit(fn, config, name, *args): name for name in names}
            for fut in as_completed(futures):
                try:
                    _, status, seconds = fut.result()
                    report(futures[fut], f"{status} {seconds:.1f}s")
                except BrokenProcessPool:  # a worker died (usually out of memory) and took the pool with it
                    orphaned.append(futures[fut])
                except Exception as e:
                    failed.append(futures[fut])
                    report(futures[fut], f"FAILED {type(e).__name__}: {e}")
        for name in orphaned:  # one at a time, each in its own process: only a series that kills its worker fails
            try:
                with ProcessPoolExecutor(max_workers=1, mp_context=context) as pool:
                    _, status, seconds = pool.submit(fn, config, name, *args).result()
                report(name, f"{status} {seconds:.1f}s")
            except Exception as e:
                failed.append(name)
                report(name, f"FAILED {type(e).__name__}: {e}")
    return failed


def _score_task(config, name, detector_id, track, use_gpu):
    return _score_one(config, detector_id, track, name, use_gpu)


def stage_score(config) -> list[str]:
    run = config["run"]
    detector.build(config, run["detector"], run["track"])  # fail fast on a bad detector entry
    use_gpu = bool(config["detectors"][run["detector"]].get("gpu", False))
    names = data.series_names(config, run["track"], run["split"], run["limit"])
    return _map_series(_score_task, config, names, 1 if use_gpu else run["workers"],
                       run["detector"], run["track"], use_gpu)


# --- stage: evaluate -------------------------------------------------------------------------------------------

def _evaluate_one(config, detector_id, track, name):
    from . import metrics
    from TSB_AD.utils.slidingWindows import find_length_rank
    run = config["run"]
    _, params = detector.build(config, detector_id, track)
    series = data.load(config, track, name, run["region"])
    s_key = score_key(config, detector_id, params, series.digest, run["region"])
    m_key = metrics_key(config, s_key, track)
    if cache.has_metrics(m_key):
        return name, "cached", 0.0
    if not cache.has_score(s_key):
        raise FileNotFoundError("no cached score; run the `score` stage first")
    score, info = cache.load_score(s_key)
    t0 = time.perf_counter()
    start = series.train_len if run["region"] == "holdout" else 0  # holdout: metrics on the points after the prefix
    values_in, label = series.data[start:], series.label[start:]
    window = fixed_window(config, track)
    if window is None:
        window = int(find_length_rank(values_in[:, 0].reshape(-1, 1), rank=1))  # as TSB-AD's benchmark scripts
    values = metrics.compute(score[start:], label, window, config["metrics"]["include"], config["metrics"]["vus"])
    cache.save_metrics(m_key, {"series": name, "detector_id": detector_id, "sliding_window": window,
                               "metrics": values,
                               "seconds": info["seconds"], "n_points": info["n_points"],
                               "n_channels": info["n_channels"], "peak_gpu_mb": info["peak_gpu_mb"],
                               "workers": info["workers"]})
    return name, "ran", time.perf_counter() - t0


def _evaluate_task(config, name, detector_id, track):
    return _evaluate_one(config, detector_id, track, name)


def stage_evaluate(config) -> list[str]:
    run = config["run"]
    names = data.series_names(config, run["track"], run["split"], run["limit"])
    return _map_series(_evaluate_task, config, names, run["workers"], run["detector"], run["track"])


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("stage", choices=["score", "evaluate", "run", "show-config"])
    parser.add_argument("--config", default=str(CONFIG))
    parser.add_argument("--set", dest="overrides", action="append", default=[])
    args = parser.parse_args()
    config = load_config(args.config, args.overrides)
    if args.stage == "show-config":
        print(yaml.safe_dump(config, sort_keys=False))
        return
    # Worker processes inherit this; numeric libraries read it at import.
    for var in ("OMP_NUM_THREADS", "MKL_NUM_THREADS", "OPENBLAS_NUM_THREADS", "NUMEXPR_NUM_THREADS"):
        os.environ[var] = str(config["run"]["threads_per_worker"])
    failed = []
    if args.stage in ("score", "run"):
        failed += stage_score(config)
    if args.stage in ("evaluate", "run"):
        failed += stage_evaluate(config)
    if failed:
        print(f"{len(set(failed))} series failed: {sorted(set(failed))[:10]}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
