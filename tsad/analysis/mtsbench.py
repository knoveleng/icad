"""Our entries on mTSBench (track B) against the authors' per-series VUS-PR for their 24 detectors.

  python -m tsad.analysis.mtsbench

mTSBench's protocol: every detector is scored on the test split only, VUS-PR with a fixed window (the track's
`sliding_window`), unweighted mean over the 344 series. Our entries read the train split as the anomaly-free prefix
(run.region=holdout), which is what the benchmark's semi-supervised detectors train on. The table also gives the mean
of per-dataset means (the series mean is dominated by two ECG datasets) and the per-series best of the 24 published
detectors (an oracle no single method reaches). `study.mtsbench.reruns` are baselines the benchmark does not include,
run by us: zero-shot detectors under its protocol for detectors that need no training (test split only,
run.region=test), detectors that read a normal prefix as ours do (run.region=holdout); a rerun that fails on some
series (out of memory) is compared on the series it covers. `study.mtsbench.reproduction` lists detectors of ours that rerun a
published one under the benchmark's protocol (test split only, run.region=test), as a check of data and metric.
Reads the metric cache only. Writes results/analysis/mtsbench.{json,md}.
"""
import argparse

import numpy as np
import pandas as pd
from scipy.stats import wilcoxon

from .. import cache, cli
from . import _cells, _output, stats

TRACK, SPLIT = "B", "eval"
dataset = lambda name: name.split("_")[1]


def compute(config) -> dict:
    study, track = config["study"], config["resources"]["tracks"][TRACK]
    spec, boot = study["mtsbench"], study["bootstrap"]
    listing = pd.read_csv(cache.ROOT / track["file_lists"][SPLIT])
    names = listing["file_name"].tolist()
    published = pd.read_csv(cache.ROOT / track["published"]).set_index("Dataset").loc[listing["series"]]
    published.index = names
    groups = pd.Series([dataset(n) for n in names], index=names)
    summary = lambda v: {"mean": float(v.mean()), "mean_of_datasets": float(v.groupby(groups).mean().mean()), "n": int(v.notna().sum())}
    methods = {m: {**summary(published[m]), "ours": False} for m in published.columns}
    oracle = published.max(axis=1)
    ours = {}
    for cell in spec["cells"]:
        v = _cells.headline(config, TRACK, cell, names, "holdout")
        if len(v) == len(names):
            ours[cell] = pd.Series(v).reindex(names)
            methods[cell] = {**summary(ours[cell]), "ours": True, "ci": stats.bootstrap_mean(ours[cell].values, boot["n"], boot["seed"])}
    strongest = sorted(published.columns, key=lambda m: -methods[m]["mean"])[:spec["against"]]
    reruns = {}
    for cell, region in spec["reruns"].items():
        v = _cells.headline(config, TRACK, cell, names, region)
        if len(v):
            row = {"n": len(v), "region": region, "mean": float(v.mean()), "mean_of_datasets": float(v.groupby(groups[v.index]).mean().mean()),
                   "n_datasets": int(groups[v.index].nunique()), "against": {}}
            for ours_cell, o in ours.items():
                d = (o[v.index] - v).values
                row["against"][ours_cell] = {"ours_mean": float(o[v.index].mean()), "diff": stats.bootstrap_mean(d, boot["n"], boot["seed"]),
                                             "p_wilcoxon": float(wilcoxon(d).pvalue), "wins": int((d > spec["win_margin"]).sum()),
                                             "losses": int((d < -spec["win_margin"]).sum())}
            row["best_published_same_series"] = max((float(published.loc[v.index, m].mean()), m) for m in published.columns)
            reruns[cell] = row
    comparisons, datasets = {}, {}
    for cell, v in ours.items():
        comparisons[cell] = {}
        for m in strongest:
            d = (v - published[m]).values
            comparisons[cell][m] = {"diff": stats.bootstrap_mean(d, boot["n"], boot["seed"]), "p_wilcoxon": float(wilcoxon(d).pvalue),
                                    "wins": int((d > spec["win_margin"]).sum()), "losses": int((d < -spec["win_margin"]).sum())}
        per = published.groupby(groups).mean()
        datasets[cell] = {g: {"n": int((groups == g).sum()), "ours": float(v[groups == g].mean()),
                              "best_overall": float(per.loc[g, strongest[0]]), "best_here": float(per.loc[g].max()),
                              "best_here_method": per.loc[g].idxmax(), "rank": int((per.loc[g] > v[groups == g].mean()).sum()) + 1}
                          for g in sorted(set(groups), key=lambda g: -(groups == g).sum())}
    reproduction = {}
    for cell, column in spec["reproduction"].items():
        v = _cells.headline(config, TRACK, cell, names, "test").to_dict()
        if v:
            a, b = np.array(list(v.values())), published.loc[list(v), column].values
            reproduction[cell] = {"published": column, "n": len(v), "ours_mean": float(a.mean()), "published_mean": float(b.mean()),
                                  "mean_abs_diff": float(np.abs(a - b).mean()), "max_abs_diff": float(np.abs(a - b).max()),
                                  "pearson": float(np.corrcoef(a, b)[0, 1]) if len(v) > 2 else None}
    return {"track": TRACK, "headline": study["headline"], "unit": "fraction", "n": len(names), "n_datasets": int(groups.nunique()),
            "sliding_window": track["sliding_window"], "win_margin": spec["win_margin"], "methods": methods,
            "oracle": summary(oracle), "best_published": strongest[0], "comparisons": comparisons, "datasets": datasets,
            "reruns": reruns, "reproduction": reproduction, "names": study["names"]["detectors"]}


def render(r):
    f, s = (lambda x: "" if x is None else f"{x:.3f}"), (lambda x: f"{x:+.3f}")
    label = lambda m: r["names"].get(m, m) if r["methods"][m]["ours"] else m
    print("# mTSBench: ours against the published per-series results\n")
    print(f"Mean {r['headline']} on the test split of the {r['n']} series (fixed window {r['sliding_window']}), and the mean of the "
          f"{r['n_datasets']} per-dataset means. Published numbers are the authors' own, with default settings for every detector.\n")
    print("| Method | Mean over series | 95% CI | Mean over datasets |")
    print("|---|---|---|---|")
    for m, x in sorted(r["methods"].items(), key=lambda kv: -kv[1]["mean"]):
        ci = f"{f(x['ci']['lo'])}–{f(x['ci']['hi'])}" if x["ours"] else ""
        print(f"| {label(m)} | {f(x['mean'])} | {ci} | {f(x['mean_of_datasets'])} |")
    print(f"| *Per-series best of the 24 published detectors (oracle)* | {f(r['oracle']['mean'])} | | {f(r['oracle']['mean_of_datasets'])} |")
    for cell, rows in r["comparisons"].items():
        print(f"\n## {label(cell)}: paired differences\n")
        print(f"Ours minus theirs per series; 95% bootstrap interval; Wilcoxon signed-rank p; wins and losses beyond {r['win_margin']}.\n")
        print("| Against | Difference | 95% CI | p | Wins / losses |")
        print("|---|---|---|---|---|")
        for m, x in rows.items():
            print(f"| {m} | {s(x['diff']['est'])} | {s(x['diff']['lo'])} to {s(x['diff']['hi'])} | {x['p_wilcoxon']:.4f} | {x['wins']} / {x['losses']} |")
        print(f"\n## {label(cell)}: by dataset\n")
        print(f"Rank is our place among the 24 published detectors' dataset means (1 = above all of them).\n")
        print(f"| Dataset | Series | Ours | {r['best_published']} | Best published on this dataset | Rank of ours (of 25) |")
        print("|---|---|---|---|---|---|")
        for g, x in r["datasets"][cell].items():
            print(f"| {g} | {x['n']} | {f(x['ours'])} | {f(x['best_overall'])} | {f(x['best_here'])} ({x['best_here_method']}) | {x['rank']} |")
    if r["reruns"]:
        print("\n## Baselines the benchmark does not include, run by us\n")
        print("Input is what the baseline sees: the test split only (the benchmark's protocol for detectors that need no training) or "
              "the train split as a normal prefix followed by the test split, as ours. Each is compared with ours on the series it "
              "covers; a rerun covers fewer series where it runs out of GPU memory.\n")
        print("| Baseline | Input | Series | Mean | Best published on the same series | Ours on the same series | Difference | 95% CI | p | Wins / losses |")
        print("|---|---|---|---|---|---|---|---|---|---|")
        for c, x in r["reruns"].items():
            best = x["best_published_same_series"]
            for o, a in x["against"].items():
                print(f"| {r['names'].get(c, c)} | {'test only' if x['region'] == 'test' else 'train + test'} | {x['n']} | {f(x['mean'])} | {f(best[0])} ({best[1]}) | {f(a['ours_mean'])} ({label(o)}) | "
                      f"{s(a['diff']['est'])} | {s(a['diff']['lo'])} to {s(a['diff']['hi'])} | {a['p_wilcoxon']:.4f} | {a['wins']} / {a['losses']} |")
    if r["reproduction"]:
        print("\n## Reproduction check: our rerun of a published detector under the benchmark's protocol\n")
        print("| Detector | Published column | n | Ours | Published | Mean abs diff | Max abs diff | Pearson r |")
        print("|---|---|---|---|---|---|---|---|")
        for c, x in r["reproduction"].items():
            print(f"| {r['names'].get(c, c)} | {x['published']} | {x['n']} | {f(x['ours_mean'])} | {f(x['published_mean'])} | "
                  f"{f(x['mean_abs_diff'])} | {f(x['max_abs_diff'])} | {f(x['pearson'])} |")


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--set", dest="overrides", action="append", default=[])
    config = cli.load_config(overrides=parser.parse_args().overrides)
    _output.save("mtsbench", compute(config), render, fenced=False, extra_meta={"metrics": config["metrics"]})


if __name__ == "__main__":
    main()
