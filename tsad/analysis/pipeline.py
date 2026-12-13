"""Baselines inside the model-independent steps of our pipeline (tsad/baselines/multires.py).

  python -m tsad.analysis.pipeline

For every base entry in `study.pipeline.bases`, on the track and split of `study.pipeline`: the mean headline metric
of the base, of `<base>_tp` (trusted prefix) and of `<base>_mr` (six resolutions and trusted prefix), each with its
paired difference to the base, and the paired difference of each of our entries to `<base>_mr`. Run after the frozen
evaluation and used for no decision. Reads the metric cache only. Writes results/analysis/pipeline.{json,md}.
"""
import argparse

import numpy as np
from scipy.stats import wilcoxon

from .. import cli, data
from . import _cells, _output, stats


def _paired(a, b, names, boot, margin):
    d = np.array([a[n] - b[n] for n in names])
    return {"diff": stats.bootstrap_mean(d, boot["n"], boot["seed"]),
            "p_wilcoxon": float(wilcoxon(d).pvalue) if np.any(d != 0) else 1.0,
            "wins": int((d > margin).sum()), "losses": int((d < -margin).sum())}


def compute(config) -> dict:
    study = config["study"]
    spec, boot = study["pipeline"], study["bootstrap"]
    track, split = spec["track"], spec["split"]
    names = data.series_names(config, track, split, None)
    get = lambda cell: _cells.headline(config, track, cell, names).to_dict()
    ours = {c: get(c) for c in spec["ours"]}
    out = {}
    for base in spec["bases"]:
        got = {v: get(base + suffix) for v, suffix in (("base", ""), ("tp", "_tp"), ("mr", "_mr"))}
        row = {v: {"n": len(x), "of": len(names)} for v, x in got.items()}
        if all(len(x) == len(names) for x in got.values()):
            for v, x in got.items():
                row[v]["mean"] = stats.bootstrap_mean(list(x.values()), boot["n"], boot["seed"])
                if v != "base":
                    row[v]["vs_base"] = _paired(x, got["base"], names, boot, spec["win_margin"])
            row["ours_vs_mr"] = {c: _paired(o, got["mr"], names, boot, spec["win_margin"]) for c, o in ours.items()}
        out[base] = row
    return {"track": track, "split": split, "n": len(names), "headline": study["headline"], "unit": "fraction",
            "bases": spec["bases"], "ours": {c: stats.bootstrap_mean(list(o.values()), boot["n"], boot["seed"]) for c, o in ours.items()},
            "win_margin": spec["win_margin"], "values": out, "names": study["names"]["detectors"]}


def render(r):
    print(f"# Baselines inside our pipeline steps, {r['track']}/{r['split']} ({r['n']} series)\n")
    print(f"Mean {r['headline']}; in brackets the paired difference to the baseline as published or run, with * where "
          "the 95% bootstrap interval excludes zero.\n")
    star = lambda d: "*" if d["lo"] > 0 or d["hi"] < 0 else ""
    print("| Baseline | As is | Trusted prefix | Six resolutions and trusted prefix | " + " | ".join(f"{c} minus the last" for c in r["ours"]) + " |")
    print("|---|---|---|---|" + "---|" * len(r["ours"]))
    for base in r["bases"]:
        x = r["values"][base]
        if "mean" not in x["base"]:
            print(f"| {base} | incomplete: " + ", ".join(f"{v} {x[v]['n']}/{x[v]['of']}" for v in ("base", "tp", "mr")) + " |")
            continue
        cells = [f"{x['base']['mean']['est']:.3f}"]
        cells += [f"{x[v]['mean']['est']:.3f} ({x[v]['vs_base']['diff']['est']:+.3f}{star(x[v]['vs_base']['diff'])})" for v in ("tp", "mr")]
        cells += [f"{p['diff']['est']:+.3f}{star(p['diff'])} (p={p['p_wilcoxon']:.4f}, {p['wins']}/{p['losses']})" for p in x["ours_vs_mr"].values()]
        print(f"| {base} | " + " | ".join(cells) + " |")
    print("\nOurs: " + ", ".join(f"{c} {m['est']:.3f}" for c, m in r["ours"].items()))


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--set", dest="overrides", action="append", default=[])
    config = cli.load_config(overrides=parser.parse_args().overrides)
    _output.save("pipeline", compute(config), render, fenced=False, extra_meta={"metrics": config["metrics"]})


if __name__ == "__main__":
    main()
