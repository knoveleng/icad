"""Leaderboard for one track and split, with a series-by-series check against TSB-AD's published tables.

  python -m tsad.analysis.leaderboard --set run.track=U --set run.split=eval

Reads the metric cache only; it never runs a detector or computes a metric. Cells with missing series are
reported with their n. Writes results/analysis/leaderboard_<track>_<split>[_<region>].{json,md}.
"""
import argparse

import numpy as np
import pandas as pd

from .. import cache, cli, data, detector
from . import _output, stats


def reference_values(config, track, cell):
    ref = config["resources"]["references"].get(track, {}).get(cell)
    if ref is None:
        return None
    table = pd.read_csv(cache.ROOT / ref["table"])
    return dict(zip(table[ref["file_col"]], table[ref["column"]].astype(float)))


def compute(config) -> dict:
    run, study = config["run"], config["study"]
    track, split, region = run["track"], run["split"], run["region"]
    names = data.series_names(config, track, split, run["limit"])
    digests = {n: cache.content_digest(data.series_path(config, track, n)) for n in names}
    headline, boot = study["headline"], study["bootstrap"]
    rows, per_series = {}, {}
    for cell in study["cells"][track]:
        try:
            _, params = detector.build(config, cell, track)
        except FileNotFoundError:  # a model that is listed but not trained yet has no results
            continue
        found = {}
        for n in names:
            k = cli.metrics_key(config, cli.score_key(config, cell, params, digests[n], region), track)
            if cache.has_metrics(k):
                found[n] = cache.load_metrics(k)
        if not found:
            continue
        per_series[cell] = {n: m["metrics"][headline] for n, m in found.items()}
        seconds = sum(m["seconds"] for m in found.values())
        points = sum(m["n_points"] for m in found.values())
        gpu = [m["peak_gpu_mb"] for m in found.values() if m["peak_gpu_mb"] is not None]
        row = {"n": len(found), "n_expected": len(names),
               "headline": stats.bootstrap_mean(list(per_series[cell].values()), boot["n"], boot["seed"]),
               "means": {c: float(np.mean([m["metrics"][c] for m in found.values()])) for c in study["columns"]},
               "runtime": {"unit": "seconds, detector only", "total": seconds, "mean_per_series": seconds / len(found),
                           "points_per_second": points / seconds if seconds > 0 else None,
                           "peak_gpu_mb": max(gpu) if gpu else None,
                           "workers": sorted({m["workers"] for m in found.values()})}}
        ref = reference_values(config, track, cell)
        if ref is not None:
            both = [n for n in found if n in ref and np.isfinite(ref[n])]
            if both:
                ours, theirs = np.array([per_series[cell][n] for n in both]), np.array([ref[n] for n in both])
                row["reference"] = {"metric": headline, "n": len(both), "ours_mean": float(ours.mean()),
                                    "published_mean": float(theirs.mean()),
                                    "mean_abs_diff": float(np.abs(ours - theirs).mean()),
                                    "max_abs_diff": float(np.abs(ours - theirs).max()),
                                    "pearson_r": float(np.corrcoef(ours, theirs)[0, 1]) if len(both) > 2 else None}
        rows[cell] = row
    # Rank only detectors that cover the split: a handful of cached series (e.g. files that are byte-identical
    # to tuning files) must not shrink the ranked set to those series.
    covered = {c: v for c, v in per_series.items() if len(v) >= study["rank_min_coverage"] * len(names)}
    ranks, n_common = stats.average_ranks(covered)
    for cell in rows:
        rows[cell]["avg_rank"] = ranks.get(cell)
    return {"track": track, "split": split, "region": region, "headline": headline, "unit": "fraction",
            "n_series": len(names), "n_series_ranked": n_common, "rows": rows,
            "names": study["names"]["detectors"]}


def render(r):
    f = lambda x, d=3: "–" if x is None else f"{x:.{d}f}"
    cols = [c for c in next(iter(r["rows"].values()))["means"] if c != r["headline"]] if r["rows"] else []
    print(f"# TSB-AD-{r['track']} {r['split']} split ({r['n_series']} series, region: {r['region']})\n")
    print(f"Mean {r['headline']} with 95% bootstrap interval over series; average rank over the "
          f"{r['n_series_ranked']} series shared by the detectors that cover the split. F1-family columns are oracle maxima over thresholds.\n")
    print("| Detector | n | " + r["headline"] + " | 95% CI | Avg rank | " + " | ".join(cols) + " |")
    print("|---|---|---|---|---|" + "---|" * len(cols))
    order = sorted(r["rows"], key=lambda c: -r["rows"][c]["headline"]["est"])
    for c in order:
        row, h = r["rows"][c], r["rows"][c]["headline"]
        print(f"| {r['names'].get(c, c)} | {row['n']}/{row['n_expected']} | {f(h['est'])} | "
              f"{f(h['lo'])}–{f(h['hi'])} | {f(row['avg_rank'], 2)} | " + " | ".join(f(row["means"][x]) for x in cols) + " |")
    refs = [c for c in order if "reference" in r["rows"][c]]
    if refs:
        print(f"\n## Reproduction check against TSB-AD's published per-series {r['headline']}\n")
        print("| Detector | n | Ours | Published | Mean abs diff | Max abs diff | Pearson r |")
        print("|---|---|---|---|---|---|---|")
        for c in refs:
            x = r["rows"][c]["reference"]
            print(f"| {r['names'].get(c, c)} | {x['n']} | {f(x['ours_mean'])} | {f(x['published_mean'])} | "
                  f"{f(x['mean_abs_diff'])} | {f(x['max_abs_diff'])} | {f(x['pearson_r'])} |")
    print("\n## Cost (detector run only, this machine)\n")
    print("| Detector | Total s | Mean s per series | Points per s | Peak GPU MB | Parallel workers |")
    print("|---|---|---|---|---|---|")
    for c in order:
        t = r["rows"][c]["runtime"]
        print(f"| {r['names'].get(c, c)} | {f(t['total'], 1)} | {f(t['mean_per_series'], 2)} | "
              f"{f(t['points_per_second'], 0)} | {f(t['peak_gpu_mb'], 0)} | {t['workers']} |")


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--set", dest="overrides", action="append", default=[])
    args = parser.parse_args()
    config = cli.load_config(overrides=args.overrides)
    run = config["run"]
    name = f"leaderboard_{run['track']}_{run['split']}" + ("" if run["region"] == "full" else f"_{run['region']}")
    _output.save(name, compute(config), render, fenced=False,
                 extra_meta={"run": run, "metrics": config["metrics"], "tsb_ad": config["resources"]["tsb_ad"]})


if __name__ == "__main__":
    main()
