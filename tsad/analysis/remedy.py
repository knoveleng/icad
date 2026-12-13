"""The join-aware pipeline against the frozen pipeline, paired series by series, on every track both were run on.

  python -m tsad.analysis.remedy

For each track in `study.remedy.tracks` and each pair in `study.remedy.pairs` (candidate, frozen): both means, the
paired difference with its bootstrap interval over series, the Wilcoxon signed-rank p-value, and wins and losses
beyond `study.remedy.win_margin`; per dataset where `by_dataset` is set. Reads the metric cache only. Writes
results/analysis/remedy.{json,md}.
"""
import argparse

import numpy as np
from scipy.stats import wilcoxon

from .. import cli, data
from . import _cells, _output, stats

dataset = lambda name: name.split("_")[1]


def compute(config) -> dict:
    study = config["study"]
    spec, boot = study["remedy"], study["bootstrap"]
    tracks = {}
    for t in spec["tracks"]:
        names = data.series_names(config, t["track"], t["split"], None)
        pairs = {}
        for new, old in spec["pairs"]:
            a = _cells.headline(config, t["track"], new, names, t["region"])
            b = _cells.headline(config, t["track"], old, names, t["region"])
            common = a.index.intersection(b.index)
            d = (a[common] - b[common]).values
            row = {"new": new, "old": old, "n": len(d), "of": len(names),
                   "mean_new": stats.bootstrap_mean(a[common].values, boot["n"], boot["seed"]),
                   "mean_old": stats.bootstrap_mean(b[common].values, boot["n"], boot["seed"]),
                   "diff": stats.bootstrap_mean(d, boot["n"], boot["seed"]),
                   "p_wilcoxon": float(wilcoxon(d).pvalue) if np.any(d != 0) else 1.0,
                   "changed": int((d != 0).sum()),
                   "wins": int((d > spec["win_margin"]).sum()), "losses": int((d < -spec["win_margin"]).sum())}
            if t.get("by_dataset"):
                groups = [dataset(n) for n in common]
                row["by_dataset"] = {g: {"n": int(sum(x == g for x in groups)),
                                         "mean_new": float(np.mean([a[n] for n, x in zip(common, groups) if x == g])),
                                         "mean_old": float(np.mean([b[n] for n, x in zip(common, groups) if x == g]))}
                                     for g in sorted(set(groups))}
            pairs[new] = row
        tracks[t["track"]] = {"split": t["split"], "region": t["region"], "n": len(names), "pairs": pairs}
    return {"headline": study["headline"], "unit": "fraction", "win_margin": spec["win_margin"], "tracks": tracks,
            "names": study["names"]["detectors"]}


def render(r):
    print("# Join-aware pipeline against the frozen pipeline, paired by series\n")
    print(f"Mean {r['headline']}; difference = candidate minus frozen; wins and losses beyond {r['win_margin']}.\n")
    print("| Track | Candidate | Frozen | Series | Candidate | Frozen | Difference | 95% CI | p | Wins / losses |")
    print("|---|---|---|---|---|---|---|---|---|---|")
    for track, t in r["tracks"].items():
        for x in t["pairs"].values():
            d = x["diff"]
            print(f"| {track} | {x['new']} | {x['old']} | {x['n']} of {x['of']} | {x['mean_new']['est']:.3f} | {x['mean_old']['est']:.3f} | "
                  f"{d['est']:+.3f} | {d['lo']:+.3f} to {d['hi']:+.3f} | {x['p_wilcoxon']:.4f} | {x['wins']} / {x['losses']} |")


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--set", dest="overrides", action="append", default=[])
    config = cli.load_config(overrides=parser.parse_args().overrides)
    _output.save("remedy", compute(config), render, fenced=False)


if __name__ == "__main__":
    main()
