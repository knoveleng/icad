"""Held-out tracks TU and TM (TAB series that neither TSB-AD nor mTSBench contains): ours against baselines run by us.

  python -m tsad.analysis.heldout

Every detector sees TAB's train split as the prefix and then the test split (run.region=holdout); the headline metric
is computed on the test split, as on TSB-AD otherwise. For each track: the mean over series of every entry in
`study.heldout.ours` and `study.heldout.baselines.<track>` that has results (with the number of series it covers), the
mean of per-dataset means, the mean over the series whose prefix has no labelled anomaly, per-dataset means, and
paired differences of each of ours to each baseline on the series both cover (bootstrap interval over series, Wilcoxon
signed-rank test, wins and losses beyond `study.heldout.win_margin`), and each method's run time and peak GPU memory.
`study.heldout.posthoc` names the entries of ours
that were developed after the run. TAB's own published numbers are not used: its
leaderboard was unreachable and its VUS window differs. Reads the metric cache only. Writes
results/analysis/heldout.{json,md}.

  python -m tsad.analysis.heldout --study path

reads the block `study.path` in place of `study.heldout` and writes results/analysis/path.{json,md}: the PATH tracks PA
and PB (scripts/make_path.py), with the same tables; series are grouped by anomaly type (`group: kind`), and the frozen
pipeline is listed among the comparisons, so the paired differences of the fixed entries include those to it.
`regions` names baselines that were run on the test sequence alone (run.region=test; same points scored).
"""
import argparse

import numpy as np
import pandas as pd
from scipy.stats import wilcoxon

from .. import cache, cli
from . import _cells, _output, stats

SPLIT, REGION = "eval", "holdout"
GROUP = {"dataset": lambda name: name.split("_")[1], "kind": lambda name: name.split("_")[4].split("-")[1]}


def _values(config, track, cell, names, region=REGION):
    found = _cells.cached_metrics(config, track, cell, names, region)
    return pd.Series({n: m["metrics"][config["study"]["headline"]] for n, m in found.items()}, dtype=float), _cost(list(found.values()))


def _cost(found) -> dict:
    """Detector run time on this machine (training on the prefix included, where a method trains) and peak GPU memory."""
    seconds, gpu = sum(m["seconds"] for m in found), [m["peak_gpu_mb"] for m in found if m["peak_gpu_mb"] is not None]
    return {"unit": "seconds, detector only", "mean_per_series": seconds / len(found) if found else None,
            "points_per_second": sum(m["n_points"] for m in found) / seconds if seconds > 0 else None,
            "peak_gpu_mb": max(gpu) if gpu else None, "workers": max((m["workers"] for m in found), default=None)}


def compute(config, which="heldout") -> dict:
    study = config["study"]
    spec, boot = study[which], study["bootstrap"]
    dataset = GROUP[spec.get("group", "dataset")]
    tracks = {}
    for track, baselines in spec["baselines"].items():
        listing = pd.read_csv(cache.ROOT / config["resources"]["tracks"][track]["file_lists"][SPLIT])
        names = listing["file_name"].tolist()
        clean = listing.loc[listing["clean_prefix"], "file_name"].tolist() if "clean_prefix" in listing else names
        groups = pd.Series([dataset(n) for n in names], index=names)
        read = {c: _values(config, track, c, names, spec.get("regions", {}).get(c, REGION)) for c in [*spec["ours"], *baselines]}
        got, cost = {c: v for c, (v, _) in read.items() if len(v)}, {c: x for c, (_, x) in read.items()}
        methods = {}
        for c, v in got.items():
            methods[c] = {"ours": c in spec["ours"], "n": len(v), "mean": stats.bootstrap_mean(v.values, boot["n"], boot["seed"]),
                          "mean_of_datasets": float(v.groupby(groups[v.index]).mean().mean()),
                          "mean_clean_prefix": float(v[v.index.isin(clean)].mean()),
                          "by_dataset": {g: float(x.mean()) for g, x in v.groupby(groups[v.index])}, "cost": cost[c]}
        comparisons = {}
        for o in (c for c in got if c in spec["ours"]):
            comparisons[o] = {}
            for b in (c for c in got if c not in spec["ours"]):
                common = got[o].index.intersection(got[b].index)
                d = (got[o][common] - got[b][common]).values
                comparisons[o][b] = {"n": len(d), "diff": stats.bootstrap_mean(d, boot["n"], boot["seed"]),
                                     "p_wilcoxon": float(wilcoxon(d).pvalue) if np.any(d != 0) else 1.0,
                                     "wins": int((d > spec["win_margin"]).sum()), "losses": int((d < -spec["win_margin"]).sum())}
        tracks[track] = {"n": len(names), "n_clean_prefix": len(clean), "datasets": groups.value_counts().to_dict(),
                         "methods": methods, "comparisons": comparisons}
    return {"headline": study["headline"], "unit": "fraction", "region": REGION, "win_margin": spec["win_margin"],
            "posthoc": spec["posthoc"], "tracks": tracks, "title": spec.get("title"), "intro": spec.get("intro"), "names": study["names"]["detectors"]}


def render(r):
    f, s = (lambda x: f"{x:.3f}"), (lambda x: f"{x:+.3f}")
    print(f"# {r.get('title') or 'Held-out TAB series: ours against baselines run by us'}\n")
    if r.get("intro"):
        print(f"Mean {r['headline']} on the points after the prefix. {r['intro']}\n")
    else:
        print(f"Mean {r['headline']} on the test split; every detector reads TAB's train split as the prefix. Entries of ours were "
              "fixed before this one run, except the post-hoc variants (" + ", ".join(r["names"].get(c, c) for c in r["posthoc"]) + "): "
              "those were developed after it, on other data, in response to its result, and run once. A method covers fewer series "
              "where it failed.\n")
    for track, t in r["tracks"].items():
        label = lambda c: r["names"].get(c, c)
        sets = ", ".join(f"{g} {n}" for g, n in t["datasets"].items())
        print(f"## Track {track}: {t['n']} series ({sets})\n")
        several = len(t["datasets"]) > 1
        print("| Method | Series | Mean over series | 95% CI | " + ("Mean over datasets | " if several else "")
              + f"Clean prefix ({t['n_clean_prefix']}) |" + "".join(f" {g} |" for g in t["datasets"]))
        print("|---|---|---|---|---|" + ("---|" if several else "") + "---|" * len(t["datasets"]))
        for c, x in sorted(t["methods"].items(), key=lambda kv: -kv[1]["mean"]["est"]):
            name = f"**{label(c)}**" if x["ours"] else label(c)
            print(f"| {name} | {x['n']} | {f(x['mean']['est'])} | {f(x['mean']['lo'])}–{f(x['mean']['hi'])} | "
                  + (f"{f(x['mean_of_datasets'])} | " if several else "") + f"{f(x['mean_clean_prefix'])} |"
                  + "".join(f" {f(x['by_dataset'][g]) if g in x['by_dataset'] else ''} |" for g in t["datasets"]))
        print(f"\n### Cost on track {track}\n")
        print("Detector run only, on this machine (one 24 GB GPU); for methods trained per series the time includes that training. "
              "CPU methods ran several series in parallel (workers), so their times are per series under that load.\n")
        print("| Method | Mean s per series | Points per s | Peak GPU MB | Parallel workers |")
        print("|---|---|---|---|---|")
        n = lambda x, d: "" if x is None else f"{x:.{d}f}"
        for c, x in sorted(t["methods"].items(), key=lambda kv: -kv[1]["mean"]["est"]):
            k = x["cost"]
            print(f"| {label(c)} | {n(k['mean_per_series'], 2)} | {n(k['points_per_second'], 0)} | {n(k['peak_gpu_mb'], 0)} | {k['workers']} |")
        for o, rows in t["comparisons"].items():
            print(f"\n### {label(o)}: paired differences on track {track}\n")
            print(f"Ours minus the baseline per series; wins and losses beyond {r['win_margin']}.\n")
            print("| Against | Series | Difference | 95% CI | p | Wins / losses |")
            print("|---|---|---|---|---|---|")
            for b, x in sorted(rows.items(), key=lambda kv: kv[1]["diff"]["est"]):
                print(f"| {label(b)} | {x['n']} | {s(x['diff']['est'])} | {s(x['diff']['lo'])} to {s(x['diff']['hi'])} | "
                      f"{x['p_wilcoxon']:.4f} | {x['wins']} / {x['losses']} |")
        print()


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--set", dest="overrides", action="append", default=[])
    parser.add_argument("--study", default="heldout")
    args = parser.parse_args()
    config = cli.load_config(overrides=args.overrides)
    _output.save(args.study, compute(config, args.study), render, fenced=False, extra_meta={"metrics": config["metrics"]})


if __name__ == "__main__":
    main()
