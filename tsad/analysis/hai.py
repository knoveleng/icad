"""Development tracks with a separately recorded prefix (HM: HAI testbed recordings; TE: Tennessee Eastman runs): the
frozen single model, its variants and baselines.

  python -m tsad.analysis.hai [--study tep]

`--study` names the block of `study` to read (default `hai`; its `track` defaults to HM). For each table in its
`tables` (a split of the track and the region it was run with): the mean of the headline
metric over series and over the groups of series (HAI: the four dataset versions; TE: the 20 faults) for every entry
that has results on all series, and each entry's paired difference to its `base` (bootstrap interval over series, Wilcoxon signed-rank test, wins and
losses beyond `study.hai.win_margin`). Recordings of one version, and stretches of one recording, share a plant
configuration, so the series are not independent and the intervals are too narrow; the per-version means show whether
a difference holds across versions. Everything here is development data. Reads the metric cache only.
Writes results/analysis/<study>.{json,md}.
"""
import argparse

import numpy as np
import pandas as pd
from scipy.stats import wilcoxon

from .. import cli, data
from . import _cells, _output, stats

version = lambda name: name.split("_")[4].split("-")[0]


def compute(config, which="hai") -> dict:
    study = config["study"]
    spec, boot = study[which], study["bootstrap"]
    TRACK = spec.get("track", "HM")
    tables = {}
    for t in spec["tables"]:
        names = data.series_names(config, TRACK, t["split"], None)
        groups = pd.Series([version(n) for n in names], index=names)
        got = {c: v for c in [spec["base"], *spec["cells"]] if len(v := _cells.headline(config, TRACK, c, names, t["region"], untrained_ok=True)) == len(names)}
        if spec["base"] not in got:
            continue
        base, rows = got[spec["base"]], {}
        for c, v in got.items():
            d = (v[names] - base[names]).values
            rows[c] = {"mean": float(v.mean()), "mean_of_versions": float(v.groupby(groups).mean().mean()),
                       "by_version": {g: float(x.mean()) for g, x in v.groupby(groups)},
                       "vs_base": None if c == spec["base"] else {
                           "diff": stats.bootstrap_mean(d, boot["n"], boot["seed"]),
                           "p_wilcoxon": float(wilcoxon(d).pvalue) if np.any(d != 0) else 1.0,
                           "wins": int((d > spec["win_margin"]).sum()), "losses": int((d < -spec["win_margin"]).sum())}}
        tables[t["split"]] = {"region": t["region"], "n": len(names), "versions": groups.value_counts().sort_index().to_dict(), "methods": rows}
    return {"headline": study["headline"], "unit": "fraction", "base": spec["base"], "win_margin": spec["win_margin"],
            "title": spec.get("title", "Development track HM: HAI testbed recordings"), "groups": spec.get("groups", "versions"),
            "tables": tables, "names": study["names"]["detectors"]}


def render(r):
    f, name = (lambda x: f"{x:.3f}"), (lambda c: r["names"].get(c, c))
    print(f"# {r['title']}\n")
    print(f"Mean {r['headline']}. Development data, made after every benchmark had been seen: not a held-out result. Series of one "
          f"group are not independent, so the intervals are too narrow. Differences are to {name(r['base'])}; wins and losses "
          f"beyond {r['win_margin']}.\n")
    for split, t in r["tables"].items():
        where = "the points after the prefix" if t["region"] == "holdout" else "the whole series"
        print(f"## Split {split}: {t['n']} series, metric on {where}\n")
        print(f"| Entry | Mean over series | Mean over {r['groups']} |" + "".join(f" {g} ({n}) |" for g, n in t["versions"].items())
              + " Difference | 95% CI | p | Wins / losses |")
        print("|---|---|---|" + "---|" * len(t["versions"]) + "---|---|---|---|")
        for c, x in sorted(t["methods"].items(), key=lambda kv: -kv[1]["mean"]):
            b = x["vs_base"]
            tail = " | | | |" if b is None else (f" {b['diff']['est']:+.3f} | {b['diff']['lo']:+.3f} to {b['diff']['hi']:+.3f} | "
                                                 f"{b['p_wilcoxon']:.4f} | {b['wins']} / {b['losses']} |")
            print(f"| {name(c)} | {f(x['mean'])} | {f(x['mean_of_versions'])} |" + "".join(f" {f(x['by_version'][g])} |" for g in t["versions"]) + tail)
        print()


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--set", dest="overrides", action="append", default=[])
    parser.add_argument("--study", default="hai")
    args = parser.parse_args()
    config = cli.load_config(overrides=args.overrides)
    _output.save(args.study, compute(config, args.study), render, fenced=False, extra_meta={"metrics": config["metrics"]})


if __name__ == "__main__":
    main()
