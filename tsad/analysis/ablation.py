"""Ablation table: each entry in `study.ablation.rows.<track>` against the base entry, split by split.

  python -m tsad.analysis.ablation --set run.track=U

For every split in `study.ablation.splits.<track>`: the mean of the headline metric of each row that covers the whole
split, and its paired difference to `study.ablation.base` (bootstrap interval over series, Wilcoxon signed-rank test).
Rows on the evaluation split are ablations of an entry frozen beforehand, not candidates. Reads the metric cache only.
Writes results/analysis/ablation_<track>.{json,md}.
"""
import argparse

import numpy as np
from scipy.stats import wilcoxon

from .. import cli, data
from . import _cells, _output, stats


def compute(config) -> dict:
    study, track = config["study"], config["run"]["track"]
    spec, boot = study["ablation"], study["bootstrap"]
    rows, splits = spec["rows"][track], spec["splits"][track]
    out = {s: {} for s in splits}
    for split in splits:
        names = data.series_names(config, track, split, None)
        got = {c: _cells.headline(config, track, c, names).to_dict() for c in [spec["base"], *rows]}
        base = got[spec["base"]]
        for cell in rows:
            v = got[cell]
            if len(v) != len(names):
                out[split][cell] = {"n": len(v), "of": len(names)}
                continue
            row = {"n": len(v), "of": len(names), "mean": stats.bootstrap_mean(list(v.values()), boot["n"], boot["seed"])}
            if cell != spec["base"] and len(base) == len(names):
                d = np.array([v[n] - base[n] for n in names])
                row["vs_base"] = {"diff": stats.bootstrap_mean(d, boot["n"], boot["seed"]),
                                  "p_wilcoxon": float(wilcoxon(d).pvalue) if np.any(d != 0) else 1.0,
                                  "wins": int((d > spec["win_margin"]).sum()), "losses": int((d < -spec["win_margin"]).sum())}
            out[split][cell] = row
    return {"track": track, "headline": study["headline"], "unit": "fraction", "base": spec["base"], "rows": rows, "splits": splits,
            "win_margin": spec["win_margin"], "values": out, "names": study["names"]["detectors"]}


def render(r):
    print(f"# Ablations on TSB-AD-{r['track']}\n")
    print(f"Mean {r['headline']} per split; in brackets the paired difference to the base entry "
          f"({r['names'].get(r['base'], r['base'])}), with * where the Wilcoxon signed-rank p-value is below 0.05. "
          "Empty cells are entries without complete results on that split.\n")
    print("| Entry | " + " | ".join(f"{s} ({next(iter(r['values'][s].values()))['of']})" for s in r["splits"]) + " |")
    print("|---|" + "---|" * len(r["splits"]))
    for cell in r["rows"]:
        cells = []
        for s in r["splits"]:
            x = r["values"][s][cell]
            if "mean" not in x:
                cells.append("")
            elif "vs_base" not in x:
                cells.append(f"{x['mean']['est']:.3f}")
            else:
                b = x["vs_base"]
                cells.append(f"{x['mean']['est']:.3f} ({b['diff']['est']:+.3f}{'*' if b['p_wilcoxon'] < 0.05 else ''})")
        print(f"| {r['names'].get(cell, cell)} | " + " | ".join(cells) + " |")
    for s in r["splits"]:
        rows = [(c, r["values"][s][c]) for c in r["rows"] if "vs_base" in r["values"][s][c]]
        if not rows:
            continue
        print(f"\n## {s}: paired differences to the base entry\n")
        print(f"| Entry | Difference | 95% CI | p | Wins / losses (beyond {r['win_margin']}) |")
        print("|---|---|---|---|---|")
        for c, x in rows:
            b = x["vs_base"]
            print(f"| {r['names'].get(c, c)} | {b['diff']['est']:+.3f} | {b['diff']['lo']:+.3f} to {b['diff']['hi']:+.3f} | "
                  f"{b['p_wilcoxon']:.4f} | {b['wins']} / {b['losses']} |")


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--set", dest="overrides", action="append", default=[])
    config = cli.load_config(overrides=parser.parse_args().overrides)
    _output.save(f"ablation_{config['run']['track']}", compute(config), render, fenced=False, extra_meta={"metrics": config["metrics"]})


if __name__ == "__main__":
    main()
