"""Estimate of the evaluation-split headline metric that does not use the evaluation split's labels or our scores on it.

  python -m tsad.analysis.evalmix

For each cell in `study.evalmix.cells`: the per-dataset mean of the headline metric, taken from the spare split
where it has the dataset (UCR, YAHOO, WSD, Stock: 10 to 224 series each) and from the tuning split otherwise (1 to 5
series each), weighted by the number of series each dataset has in the evaluation list. `study.evalmix.published`
gives the actual evaluation means of baselines, as a check on the estimate. Univariate track only (the multivariate
track has no spare series). Reads the metric cache only. Writes results/analysis/evalmix_U.{json,md}.
"""
import argparse
import collections

import numpy as np

from .. import cli, data
from . import _cells, _output

TRACK = "U"
dataset = lambda name: name.split("_")[1]


def compute(config) -> dict:
    study = config["study"]
    counts = collections.Counter(dataset(n) for n in data.series_names(config, TRACK, "eval", None))
    n_split = {s: len(data.series_names(config, TRACK, s, None)) for s in ("tuning", "spare")}
    spare_sets = {dataset(n) for n in data.series_names(config, TRACK, "spare", None)}
    rows, skipped = {}, []
    for cell in study["evalmix"]["cells"]:
        try:
            got = {s: _cells.headline(config, TRACK, cell, data.series_names(config, TRACK, s, None)).to_dict() for s in ("tuning", "spare")}
        except FileNotFoundError:
            skipped.append(cell)
            continue
        if any(len(got[s]) != n_split[s] for s in got):  # an estimate needs both splits in full
            skipped.append(cell)
            continue
        per = {}
        for g in counts:
            values = [v for n, v in got["spare" if g in spare_sets else "tuning"].items() if dataset(n) == g]
            if values:
                per[g] = {"mean": float(np.mean(values)), "n": len(values), "from": "spare" if g in spare_sets else "tuning"}
        covered = sum(counts[g] for g in per)
        rows[cell] = {"estimate": sum(counts[g] * per[g]["mean"] for g in per) / covered, "n_eval_covered": covered,
                      "tuning": float(np.mean(list(got["tuning"].values()))), "spare": float(np.mean(list(got["spare"].values()))),
                      "datasets": per, "published_eval": study["evalmix"]["published"].get(cell)}
    return {"track": TRACK, "headline": study["headline"], "unit": "fraction", "eval_counts": dict(counts),
            "n_eval": sum(counts.values()), "rows": rows, "skipped": skipped, "names": study["names"]["detectors"]}


def render(r):
    f = lambda x: "" if x is None else f"{x:.3f}"
    print(f"# Estimated {r['headline']} on the TSB-AD-{r['track']} evaluation mix\n")
    print("Per-dataset means from the spare split (UCR, YAHOO, WSD, Stock) or the tuning split (all others), weighted by "
          "evaluation counts. Datasets with one or two tuning series make the estimate noisy (about 0.01).\n")
    print("| Detector | Estimate | Published evaluation mean | Tuning (48) | Spare (472) |")
    print("|---|---|---|---|---|")
    for cell, row in sorted(r["rows"].items(), key=lambda kv: -kv[1]["estimate"]):
        print(f"| {r['names'].get(cell, cell)} | {f(row['estimate'])} | {f(row['published_eval'])} | {f(row['tuning'])} | {f(row['spare'])} |")
    cells = list(r["rows"])
    print("\n## By dataset\n")
    print("| Dataset | Evaluation series | From | " + " | ".join(cells) + " |")
    print("|---|---|---|" + "---|" * len(cells))
    for g, n in sorted(r["eval_counts"].items(), key=lambda kv: -kv[1]):
        have = [r["rows"][c]["datasets"].get(g) for c in cells]
        if any(have):
            src = next(h for h in have if h)
            print(f"| {g} | {n} | {src['from']} ({src['n']}) | " + " | ".join(f(h["mean"]) if h else "" for h in have) + " |")
    if r["skipped"]:
        print(f"\nNot shown (no complete tuning and spare results): {', '.join(r['skipped'])}")


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--set", dest="overrides", action="append", default=[])
    config = cli.load_config(overrides=parser.parse_args().overrides)
    _output.save(f"evalmix_{TRACK}", compute(config), render, fenced=False, extra_meta={"metrics": config["metrics"]})


if __name__ == "__main__":
    main()
