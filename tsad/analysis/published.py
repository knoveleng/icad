"""Our evaluation-split results against every published per-series table shipped with TSB-AD.

  python -m tsad.analysis.published --set run.track=U

For the cells in `study.published.cells`: the mean of the headline metric on the evaluation split next to every
method in TSB-AD's merged table and in every leaderboard file, on all series and on the distinct series (series whose
values equal a tuning series or an earlier evaluation series removed); paired differences against the strongest
published entries (bootstrap interval over series, Wilcoxon signed-rank test, wins and losses beyond
`study.published.win_margin`); and a per-dataset comparison with the best published entry. Published values are the
authors' own numbers, not our reruns. Reads the metric cache only. Writes results/analysis/published_<track>_eval.{json,md}.

Leaderboard files do not share a layout: the score column is `VUS-PR` in some and named after the method in others,
and the series column is `file`, `filename` or unnamed. A reader that expects one layout skips the strongest entries.
"""
import argparse
import hashlib

import pandas as pd
from scipy.stats import wilcoxon

from .. import cache, cli, data
from . import _cells, _output, stats

SPLIT = "eval"
NOT_METHODS = {"ts_len", "anomaly_len", "num_anomaly", "avg_anomaly_len", "anomaly_ratio", "point_anomaly", "seq_anomaly"}
dataset = lambda name: name.split("_")[1]


def published_table(config, track) -> pd.DataFrame:
    """Series x method table of the published headline metric. Leaderboard entries are marked with a trailing *."""
    src, headline = config["resources"]["published"][track], config["study"]["headline"]
    merged = pd.read_csv(cache.ROOT / src["merged"]).set_index("file")
    table = merged[[c for c in merged.columns if c not in NOT_METHODS and pd.api.types.is_numeric_dtype(merged[c])]].copy()
    for path in sorted((cache.ROOT / src["leaderboard_dir"]).glob(src["leaderboard_glob"])):
        x = pd.read_csv(path)
        x = x.rename(columns={next((c for c in ("file", "filename") if c in x.columns), x.columns[0]): "file"}).set_index("file")
        method = path.stem.split("_", 1)[1]
        column = headline if headline in x.columns else method if method in x.columns else None
        if column is not None:
            table[method + "*"] = pd.to_numeric(x[column], errors="coerce")
        else:  # a wide table that repeats the merged table and adds the entry's own columns
            for c in x.columns:
                if c.startswith(method):
                    table[c + "*"] = pd.to_numeric(x[c], errors="coerce")
    return table


def distinct_series(config, track) -> list[str]:
    """Evaluation series whose values equal neither a tuning series nor an earlier evaluation series."""
    digest = lambda n: hashlib.sha1(data.load(config, track, n, "full").data.tobytes()).hexdigest()
    seen, keep = {digest(n) for n in data.series_names(config, track, "tuning", None)}, []
    for n in data.series_names(config, track, SPLIT, None):
        h = digest(n)
        if h not in seen:
            keep.append(n)
        seen.add(h)
    return keep


def compute(config) -> dict:
    study, track = config["study"], config["run"]["track"]
    spec, boot = study["published"], study["bootstrap"]
    names = data.series_names(config, track, SPLIT, None)
    keep = distinct_series(config, track)
    table = published_table(config, track).reindex(names)
    ours = {}
    for cell in spec["cells"]:
        values = _cells.headline(config, track, cell, names)
        if len(values) == len(names):  # only complete runs are evaluation results
            ours[cell] = pd.Series(values).reindex(names)
    methods = {m: {"mean": float(table[m].mean()), "mean_distinct": float(table.loc[keep, m].mean()), "n": int(table[m].notna().sum()),
                   "ours": False} for m in table.columns}
    methods.update({c: {"mean": float(v.mean()), "mean_distinct": float(v.loc[keep].mean()), "n": len(v), "ours": True,
                        "ci": stats.bootstrap_mean(v.values, boot["n"], boot["seed"]),
                        "ci_distinct": stats.bootstrap_mean(v.loc[keep].values, boot["n"], boot["seed"])} for c, v in ours.items()})
    complete = [m for m in table.columns if methods[m]["n"] == len(names)]
    # average rank over series among the published methods with every series, plus each of ours in turn
    for cell, v in ours.items():
        ranks, _ = stats.average_ranks({cell: v.to_dict(), **{m: table[m].to_dict() for m in complete}})
        methods[cell]["avg_rank"] = ranks[cell]
        methods[cell]["avg_rank_best_published"] = min((ranks[m], m) for m in complete)
    ranks, _ = stats.average_ranks({m: table[m].to_dict() for m in complete})
    for m in complete:
        methods[m]["avg_rank"] = ranks[m]
    strongest = sorted(complete, key=lambda m: -methods[m]["mean"])[:spec["against"]]

    def paired(a, b, index):
        d = (a - b).loc[index].dropna()
        return {"diff": stats.bootstrap_mean(d.values, boot["n"], boot["seed"]), "n": len(d), "p_wilcoxon": float(wilcoxon(d.values).pvalue),
                "wins": int((d > spec["win_margin"]).sum()), "losses": int((d < -spec["win_margin"]).sum())}

    comparisons, datasets = {}, {}
    for cell, v in ours.items():
        comparisons[cell] = {m: {"all": paired(v, table[m], names), "distinct": paired(v, table[m], keep)} for m in strongest}
        g = pd.DataFrame({"ours": v, "theirs": table[strongest[0]], "dataset": [dataset(n) for n in names]}).groupby("dataset")
        datasets[cell] = {"against": strongest[0],
                          "rows": {k: {"n": len(x), "ours": float(x.ours.mean()), "theirs": float(x.theirs.mean())} for k, x in g}}
    return {"track": track, "split": SPLIT, "headline": study["headline"], "unit": "fraction", "n": len(names), "n_distinct": len(keep),
            "win_margin": spec["win_margin"], "top": spec["top"], "methods": methods, "comparisons": comparisons, "datasets": datasets,
            "names": study["names"]["detectors"]}


def render(r):
    f = lambda x: "" if x is None else f"{x:.3f}"
    s = lambda x: f"{x:+.3f}"
    label = lambda m: r["names"].get(m, m) if r["methods"][m]["ours"] else m
    print(f"# TSB-AD-{r['track']} evaluation split: ours against the published per-series results\n")
    print(f"Mean {r['headline']} over the {r['n']} evaluation series and over the {r['n_distinct']} distinct ones (series whose values "
          "equal a tuning series or an earlier evaluation series removed). Published numbers are the authors' own; * marks a "
          f"leaderboard entry. The {r['top']} best methods are shown.\n")
    print("| Method | All series | 95% CI | Distinct series | n | Average rank |")
    print("|---|---|---|---|---|---|")
    for m, x in sorted(r["methods"].items(), key=lambda kv: -(kv[1]["mean"] if kv[1]["n"] == r["n"] else -1))[:r["top"]]:
        ci = f"{f(x['ci']['lo'])}–{f(x['ci']['hi'])}" if x["ours"] else ""
        rank = "" if x.get("avg_rank") is None else f"{x['avg_rank']:.2f}"
        print(f"| {label(m)} | {f(x['mean'])} | {ci} | {f(x['mean_distinct'])} | {x['n']} | {rank} |")
    print("\nAverage rank over series (1 = best): published methods are ranked among themselves; each entry of ours is "
          "ranked among the published methods plus itself, where the best published rank is "
          + "; ".join(f"{x['avg_rank_best_published'][0]:.2f} ({x['avg_rank_best_published'][1]}) next to {label(m)}"
                      for m, x in r["methods"].items() if x["ours"]) + ".")
    for cell, rows in r["comparisons"].items():
        print(f"\n## {label(cell)}: paired differences\n")
        print(f"Difference in {r['headline']} per series (ours minus theirs), 95% bootstrap interval over series, Wilcoxon signed-rank "
              f"p-value; a win or loss is a difference beyond {r['win_margin']}.\n")
        print("| Against | Difference | 95% CI | p | Wins / losses | Difference, distinct | 95% CI | p |")
        print("|---|---|---|---|---|---|---|---|")
        for m, x in rows.items():
            a, d = x["all"], x["distinct"]
            print(f"| {m} | {s(a['diff']['est'])} | {s(a['diff']['lo'])} to {s(a['diff']['hi'])} | {a['p_wilcoxon']:.4f} | {a['wins']} / {a['losses']} | "
                  f"{s(d['diff']['est'])} | {s(d['diff']['lo'])} to {s(d['diff']['hi'])} | {d['p_wilcoxon']:.4f} |")
        t = r["datasets"][cell]
        print(f"\n## {label(cell)}: by dataset, against {t['against']}\n")
        print("Contribution is the dataset's share of the difference of the two means (series count x difference / all series).\n")
        print("| Dataset | Series | Ours | Theirs | Difference | Contribution |")
        print("|---|---|---|---|---|---|")
        for k, x in sorted(t["rows"].items(), key=lambda kv: -kv[1]["n"]):
            print(f"| {k} | {x['n']} | {f(x['ours'])} | {f(x['theirs'])} | {s(x['ours'] - x['theirs'])} | {s(x['n'] * (x['ours'] - x['theirs']) / r['n'])} |")


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--set", dest="overrides", action="append", default=[])
    config = cli.load_config(overrides=parser.parse_args().overrides)
    _output.save(f"published_{config['run']['track']}_{SPLIT}", compute(config), render, fenced=False, extra_meta={"metrics": config["metrics"]})


if __name__ == "__main__":
    main()
