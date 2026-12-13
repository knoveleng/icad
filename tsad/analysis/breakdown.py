"""Per-dataset and per-series view of the headline metric for the cells in `study.breakdown.<track>`.

  python -m tsad.analysis.breakdown --set run.track=U --set run.split=tuning

Reads the metric cache only. Shows where the first listed cell (the one under study) wins and loses against the
best of the cells listed in `study.breakdown.against`. Writes results/analysis/breakdown_<track>_<split>.{json,md}.
"""
import argparse

import numpy as np

from .. import cache, cli, data, detector
from . import _output


def compute(config) -> dict:
    run, study = config["run"], config["study"]
    track, split, region, headline = run["track"], run["split"], run["region"], study["headline"]
    cells, against = study["breakdown"][track], study["breakdown"]["against"]
    names = data.series_names(config, track, split, run["limit"])
    digests = {n: cache.content_digest(data.series_path(config, track, n)) for n in names}
    values, length, listed, cells = {n: {} for n in names}, {}, cells, []
    for cell in listed:
        try:
            _, params = detector.build(config, cell, track)
        except FileNotFoundError:  # a model that is listed but not trained yet has no results
            continue
        cells.append(cell)
        for n in names:
            k = cli.metrics_key(config, cli.score_key(config, cell, params, digests[n], region))
            if cache.has_metrics(k):
                m = cache.load_metrics(k)
                values[n][cell], length[n] = m["metrics"][headline], m["n_points"]
    complete = [n for n in names if len(values[n]) == len(cells)]
    focus, others = cells[0], [c for c in cells if c in against]
    series = [{"series": n, "dataset": n.split("_")[1], "n_points": length[n], **values[n],
               "best_other": max(values[n][c] for c in others),
               "gap": values[n][focus] - max(values[n][c] for c in others)} for n in complete]
    datasets = {}
    for d in sorted({s["dataset"] for s in series}):
        rows = [s for s in series if s["dataset"] == d]
        datasets[d] = {"n": len(rows), **{c: float(np.mean([s[c] for s in rows])) for c in cells}}
    return {"track": track, "split": split, "region": region, "headline": headline, "unit": "fraction",
            "cells": cells, "focus": focus, "against": others, "n_series": len(names), "n_complete": len(complete),
            "overall": {c: float(np.mean([s[c] for s in series])) for c in cells} if series else {},
            "datasets": datasets, "series": sorted(series, key=lambda s: s["gap"]),
            "names": study["names"]["detectors"]}


def render(r):
    f, cells = (lambda x: f"{x:.3f}"), r["cells"]
    label = lambda c: r["names"].get(c, c)
    print(f"# {r['headline']} by dataset, TSB-AD-{r['track']} {r['split']} split\n")
    print(f"{r['n_complete']} of {r['n_series']} series have every listed detector; only those are shown.\n")
    print("| Dataset | n | " + " | ".join(label(c) for c in cells) + " |")
    print("|---|---|" + "---|" * len(cells))
    for d, row in r["datasets"].items():
        print(f"| {d} | {row['n']} | " + " | ".join(f(row[c]) for c in cells) + " |")
    if r["overall"]:
        print(f"| **All series** | {r['n_complete']} | " + " | ".join(f(r["overall"][c]) for c in cells) + " |")
    print(f"\n## Per series: {label(r['focus'])} against the best of {', '.join(label(c) for c in r['against'])}\n")
    print("| Series | Points | " + " | ".join(label(c) for c in cells) + " | Gap to best other |")
    print("|---|---|" + "---|" * len(cells) + "---|")
    for s in r["series"]:
        print(f"| {s['series'][:-4]} | {s['n_points']} | " + " | ".join(f(s[c]) for c in cells) + f" | {s['gap']:+.3f} |")


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--set", dest="overrides", action="append", default=[])
    args = parser.parse_args()
    config = cli.load_config(overrides=args.overrides)
    run = config["run"]
    _output.save(f"breakdown_{run['track']}_{run['split']}", compute(config), render, fenced=False,
                 extra_meta={"run": run, "metrics": config["metrics"]})


if __name__ == "__main__":
    main()
