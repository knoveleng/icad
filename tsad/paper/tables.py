"""Every result table of the paper, generated from results/analysis/*.json.

  python -m tsad.paper.tables

Writes paper/tables/<section>/<name>.tex (one table per file, house style). Holds layout only: which entries a
table shows and in which order. Values, intervals and significance marks come from the result files.
"""
from .style import (LEGEND_HIB, OURS, best, ci_cell, diff_cell, load, name, num, pval, signed, write_table)

SHADED = r"\shadedword{Shaded} rows: ours."
SIGDIFF = r"\sig{Blue bold} (\signeg{red bold}): 95\% bootstrap interval above (below) zero."
VUS = r"VUS-PR\,\hib"


def _ours_last(keys):
    return [k for k in keys if k not in OURS] + [k for k in OURS if k in keys]


# every row of ours is shaded and closes its table: the frozen entries first, then variants and post-hoc entries
OURS_ALL = OURS + ("f2_dist_half", "f3_avg", "f4_avg", "f5_s0", "f7_s0", "f9_s0")


def _row(key, cells):
    cells = [name(key)] + cells
    return ("ours", cells) if key in OURS_ALL else cells


# ---- main text ---------------------------------------------------------------------------------------------
def main_results():
    pu, pm, mb, ho = load("published_U_eval"), load("published_M_eval"), load("mtsbench"), load("heldout")
    tu, tm = ho["tracks"]["TU"]["methods"], ho["tracks"]["TM"]["methods"]
    get = lambda d, k, f="mean": (d[k][f]["est"] if isinstance(d[k][f], dict) else d[k][f]) if k and k in d else None
    rerun = lambda k: mb["reruns"][k]["mean"] if k in mb["reruns"] else None
    lm = {k: x for k, x in load("leaderboard_M_eval")["rows"].items()   # baselines we ran on TSB-AD-M (no published value),
          if x["n"] == x["n_expected"]}                                # only when every series is covered
    # label, TSB-AD-U column, TSB-AD-M column, mTSBench (published column or rerun id), TAB-U id, TAB-M id
    groups = [
        ("Pretrained, zero-shot", [
            ("TimesFM", "TimesFM", "timesfm_cw", "timesfm_cw", "timesfm", "timesfm_cw"),
            ("Chronos", "Chronos", "chronos_cw", "chronos_cw", "chronos", "chronos_cw"),
            ("MOMENT", "MOMENT (ZS)", "moment_zs_cw", "moment_zs_cw", "moment_zs", "moment_zs_cw"),
            ("TSPulse", "TSPulse (ZS)*", "TSPulse (ZS)*", "tspulse_zs_m", "tspulse_zs", "tspulse_zs_m"),
            ("Time-RCD", "Time_RCD*", "Time_RCD*", "time_rcd_cw", "time_rcd", "time_rcd_cw"),
        ]),
        ("Fitted or trained on each series", [
            ("PCA", "Sub-PCA", "PCA", "PCA", "sub_pca", "pca"),
            ("CNN", "CNN", "CNN", "CNN", "cnn", "cnn"),
            ("OmniAnomaly", "OmniAnomaly", "OmniAnomaly", "OmniAnomaly", "omnianomaly", "omnianomaly"),
            ("AxonAD", "AxonAD*", "AxonAD*", "axonad", "axonad", "axonad"),
            ("Syntropic", "Syntropic*", "syntropic_cw", "syntropic_cw", "syntropic", "syntropic_cw"),
            ("CHARM", "CHARM*", "CHARM*", None, None, None),
        ]),
    ]
    columns = {}
    rows_spec = [r for _, g in groups for r in g] + [("ICAD-1", "f2_s0", "f2_s0", "f2_s0", "f2_s0", "f2_s0"),
                                                     ("ICAD", "f2_avg", "f2_avg", "f2_avg", "f2_avg", "f2_avg")]
    for label, u, m, b, a, c in rows_spec:
        columns[label] = [get(pu["methods"], u), get(pm["methods"], m) if m in pm["methods"] else get(lm, m, "headline"),
                          (get(mb["methods"], b) if b in mb["methods"] else rerun(b)) if b else None, get(tu, a), get(tm, c)]
    cells = [best({k: v[i] for k, v in columns.items()}) for i in range(5)]
    rows = []
    for title, g in groups:
        rows.append(("group", title))
        rows += [[label] + [cells[i][label] for i in range(5)] for label, *_ in g]
    rows.append(("group", "Synthetic data only, zero-shot (ours)"))
    rows += [("ours", [label] + [cells[i][label] for i in range(5)]) for label in ("ICAD-1", "ICAD")]
    # the join-aware pipeline, post-hoc on these tracks: shown below a rule and never counted for the best entry
    remedy_tracks = load("remedy")["tracks"]
    grey = lambda x: r"\textcolor{gray}{" + x + "}"   # outside the comparison, so it must not read as a missed bold
    rows += ["mid", ("ours", [grey(name("f8_avg") + r"$^\dagger$")] + [grey(num(remedy_tracks[t]["pairs"]["f8_avg"]["mean_new"]["est"]))
                                                               for t in ("U", "M", "B", "TU", "TM")])]
    n = lambda x: f"{{\\scriptsize({x})}}"
    header = ["Method", f"\\makecell{{TSB-AD\\\\U\\\\{n(pu['n'])}}}", f"\\makecell{{TSB-AD\\\\M\\\\{n(pm['n'])}}}",
              f"\\makecell{{mTS-\\\\Bench\\\\{n(mb['n'])}}}", f"\\makecell{{TAB\\\\U\\\\{n(ho['tracks']['TU']['n'])}}}",
              f"\\makecell{{TAB\\\\M\\\\{n(ho['tracks']['TM']['n'])}}}"]
    write_table("main/results.tex",
                r"\textbf{With one frozen configuration, \ours{} is first on four of five tracks.} "
                r"Mean VUS-PR\,\hib{} over series (count in parentheses). \ours: mean of four models; \oursone: one model. "
                r"On TSB-AD and mTSBench, baseline values are the authors' published per-series results where they exist; "
                r"all others are our runs, with univariate methods applied per channel on multivariate tracks. "
                r"--: not run (\cref{app:baselines}). PCA is Sub-PCA on univariate tracks. \sig{Blue bold}: best frozen entry of the column. "
                r"$^\dagger$ (grey): post-hoc, with the two rules of \cref{sec:rq3}; outside the comparison. " + SHADED + " " + LEGEND_HIB
                + r" Intervals and paired tests: \cref{app:results}.",
                "tab:main", "l r r r r r", header, rows, main=True)


# ---- appendix: benchmark tracks ----------------------------------------------------------------------------
def tsbad(track):
    p = load(f"published_{track}_eval")
    m = p["methods"]
    ours = ["f2_s0", "f2_avg", "f2_dist_half", "f3_avg", "f8_avg"] if track == "M" else ["f2_s0", "f2_avg", "f2_dist_half", "f8_avg"]
    pub = sorted((k for k in m if not m[k]["ours"]), key=lambda k: -m[k]["mean"])[:12]
    rows = []
    for k in pub[::-1] + ours:
        x = m[k]
        cells = [num(x["mean"]), ci_cell(x["ci"]) if "ci" in x else "", num(x["mean_distinct"]), num(x.get("avg_rank"), 2)]
        label = name(k) + {"f2_dist_half": r"$^\ddagger$", "f3_avg": r"$^\ddagger$", "f8_avg": r"$^\S$"}.get(k, "")
        rows.append(("ours", [label] + cells) if k in ours else [label] + cells)
    write_table(f"results/tsbad_{track.lower()}.tex",
                rf"TSB-AD-{track} evaluation split: the twelve best published methods in increasing order of the mean, then "
                rf"our entries. Mean VUS-PR over the {p['n']} series, with the 95\% bootstrap interval for the entries we ran; "
                rf"Distinct: mean over the {p['n_distinct']} series that repeat neither a tuning series nor an earlier "
                r"evaluation series; Rank: average rank over series among all listed methods of the benchmark\,\lob. "
                r"$^\ddagger$: developed after the evaluation run; $^\S$: post-hoc (\cref{sec:rq4}). " + SHADED
                + r" \hib\,/\,\lob: higher\,/\,lower is better.",
                f"tab:tsbad-{track.lower()}", "l r I r r",
                ["Method", r"\multicolumn{2}{c}{" + VUS + "}", r"Distinct\,\hib", r"Rank\,\lob"], rows)


def paired():
    rows = []
    for track in ("U", "M"):
        p = load(f"published_{track}_eval")
        for cell in ("f2_s0", "f2_avg"):
            rows.append(("group", f"{name(cell)} on TSB-AD-{track}"))
            for other, x in p["comparisons"][cell].items():
                a, d = x["all"], x["distinct"]
                rows.append([name(other), diff_cell(a["diff"]), ci_cell(a["diff"], sign=True), pval(a["p_wilcoxon"]),
                             f"{a['wins']}\\,/\\,{a['losses']}", diff_cell(d["diff"]), ci_cell(d["diff"], sign=True), pval(d["p_wilcoxon"])])
    write_table("results/paired.tex",
                r"Paired differences in VUS-PR between our frozen entries and the five strongest published entries on the "
                r"TSB-AD evaluation splits (ours minus theirs, per series). $p$: Wilcoxon signed-rank test; W/L: series won "
                r"and lost by more than 0.01; Distinct: the same on the distinct series. " + SIGDIFF,
                "tab:paired", "l r I r r r I r",
                [["", r"\multicolumn{4}{c}{All series}", r"\multicolumn{3}{c}{Distinct series}"],
                 ["Against", r"\multicolumn{2}{c}{Difference}", "$p$", "W/L", r"\multicolumn{2}{c}{Difference}", "$p$"]], rows)


def by_dataset(track):
    p = load(f"published_{track}_eval")
    d = p["datasets"]["f2_avg"]
    rows = [[k.replace("_", r"\_"), str(x["n"]), num(x["theirs"]), num(x["ours"]), signed(x["ours"] - x["theirs"])]
            for k, x in sorted(d["rows"].items(), key=lambda kv: kv[1]["ours"] - kv[1]["theirs"])]
    write_table(f"results/datasets_{track.lower()}.tex",
                rf"TSB-AD-{track} evaluation split by dataset: mean VUS-PR\,\hib{{}} of \ours{{}} and of {name(d['against'])}, "
                r"the best published entry, sorted by the difference. $n$: series.",
                f"tab:datasets-{track.lower()}", "l r r r r", ["Dataset", "$n$", name(d["against"]), r"\ours", "Difference"], rows)


def mtsbench():
    r = load("mtsbench")
    m = r["methods"]
    pub = sorted((k for k in m if not m[k]["ours"]), key=lambda k: -m[k]["mean"])[:8][::-1]
    rows = [[k, num(m[k]["mean"]), "", num(m[k]["mean_of_datasets"]), str(m[k]["n"])] for k in pub]
    rows += [[name(k) + r"$^\dagger$", num(x["mean"]), "", num(x["mean_of_datasets"]), str(x["n"])] for k, x in r["reruns"].items()]
    rows.append(["Best published per series$^\\star$", num(r["oracle"]["mean"]), "", num(r["oracle"]["mean_of_datasets"]), str(r["oracle"]["n"])])
    for k, mark in (("f2_s0", ""), ("f2_avg", ""), ("f2_dist_half", r"$^\ddagger$"), ("f8_avg", r"$^\S$")):
        x = m[k]
        cells = [name(k) + mark, num(x["mean"]), ci_cell(x["ci"]), num(x["mean_of_datasets"]), str(x["n"])]
        rows.append(("ours", cells))
    write_table("results/mtsbench.tex",
                rf"mTSBench ({r['n']} multivariate series, {r['n_datasets']} datasets): the eight best of its 24 published "
                r"detectors, seven baselines the benchmark lacks, and our entries. Datasets: mean of per-dataset means; $n$: "
                r"series covered. $^\dagger$: run by us (Time-RCD-C, Time-RCD-M, TSPulse, TimesFM-C and MOMENT-C on the test split; Syntropic-C "
                r"and AxonAD with the train split as prefix). $^\star$: the best of the 24 published detectors chosen per series with hindsight. "
                r"$^\ddagger$: developed after the TSB-AD evaluation run; $^\S$: post-hoc. " + SHADED + " " + LEGEND_HIB,
                "tab:mtsbench", "l r I r r", ["Method", r"\multicolumn{2}{c}{" + VUS + "}", r"Datasets\,\hib", "$n$"], rows)
    d = r["datasets"]["f2_avg"]
    rows = [[k.replace("_", r"\_"), str(x["n"]), num(x["best_here"]), x["best_here_method"], num(x["ours"]), str(x["rank"])]
            for k, x in sorted(d.items(), key=lambda kv: (kv[1]["rank"], kv[0].lower()))]
    write_table("results/mtsbench_datasets.tex",
                r"mTSBench by dataset: mean VUS-PR\,\hib{} of \ours{} next to the best published detector on that dataset, and "
                r"the rank of \ours{} among the 25\,\lob. $n$: series. \hib\,/\,\lob: higher\,/\,lower is better.",
                "tab:mtsbench-datasets", "l r r l r r", ["Dataset", "$n$", "Best published", "(which)", r"\ours", r"Rank\,\lob"], rows)


def _heldout_rows(t, keys, datasets, extra=()):
    rows = []
    for k in keys:
        x = t["methods"].get(k)
        if x is None:
            continue
        cells = [num(x["mean"]["est"]), ci_cell(x["mean"])] + [num(x["by_dataset"].get(g)) for g in datasets] + [e(x) for e in extra]
        rows.append(_row(k, cells))
    return rows


def _by_mean(t, keys):
    return sorted((k for k in keys if k in t["methods"]), key=lambda k: t["methods"][k]["mean"]["est"])


def tab():
    h = load("heldout")
    tu, tm = h["tracks"]["TU"], h["tracks"]["TM"]
    base = _by_mean(tu, ["const", "axonad", "lstmad", "cnn", "tspulse_zs", "timesfm", "chronos", "moment_zs", "sr", "time_rcd", "var96", "omnianomaly", "sub_pca", "syntropic"])
    rows = _heldout_rows(tu, base + ["f2_s0", "f2_avg", "f2_dist_half"], [], extra=[lambda x: num(x["mean_clean_prefix"])])
    write_table("results/tab_u.tex",
                rf"TAB-U ({tu['n']} GAIA series, held out): mean VUS-PR with its 95\% bootstrap interval. Clean prefix: mean "
                rf"over the {tu['n_clean_prefix']} series whose prefix holds no labelled anomaly. Baselines are our runs with "
                r"the hyperparameters published for TSB-AD-U. " + SHADED + " " + LEGEND_HIB,
                "tab:tab-u", "l r I r", ["Method", r"\multicolumn{2}{c}{" + VUS + "}", r"Clean prefix\,\hib"], rows)
    ds = list(tm["datasets"])
    base = _by_mean(tm, ["const", "var96", "time_rcd_cw", "syntropic_cw", "tspulse_zs_m", "timesfm_cw", "chronos_cw", "moment_zs_cw", "omnianomaly", "lstmad", "cnn", "pca", "axonad"])
    rows = _heldout_rows(tm, base, ds)
    rows += [("group", "Ours, frozen before the run")] + _heldout_rows(tm, ["f2_s0", "f2_avg"], ds)
    post = _heldout_rows(tm, ["f4_avg", "f8_s0", "f8_avg"], ds)
    rows += [("group", "Ours, developed after the run (post-hoc)")] + post
    write_table("results/tab_m.tex",
                rf"TAB-M ({tm['n']} series, held out): mean VUS-PR with its 95\% bootstrap interval, and the mean per dataset "
                r"(" + ", ".join(f"{g}: {n}" for g, n in tm["datasets"].items()) + r" series). Baselines are our runs with the "
                r"hyperparameters published for TSB-AD-M; a name ending in -C is a univariate method applied per channel; PCA does not cover PUMP. "
                + SHADED + " " + LEGEND_HIB,
                "tab:tab-m", "l r I" + " r" * len(ds) + "", ["Method", r"\multicolumn{2}{c}{" + VUS + "}"] + ds, rows)
    rows = []
    for o in ("f2_avg", "f8_avg"):
        rows.append(("group", f"{name(o)} on TAB-M" + (" (post-hoc)" if o == "f8_avg" else "")))
        for b in ("axonad", "pca", "cnn", "const"):
            x = tm["comparisons"][o][b]
            rows.append([name(b), str(x["n"]), diff_cell(x["diff"]), ci_cell(x["diff"], sign=True), pval(x["p_wilcoxon"]), f"{x['wins']}\\,/\\,{x['losses']}"])
    x = tu["comparisons"]["f2_avg"]["syntropic"]
    rows += [("group", f"{name('f2_avg')} on TAB-U"),
             [name("syntropic"), str(x["n"]), diff_cell(x["diff"]), ci_cell(x["diff"], sign=True), pval(x["p_wilcoxon"]), f"{x['wins']}\\,/\\,{x['losses']}"]]
    write_table("results/tab_paired.tex",
                r"Paired differences in VUS-PR on the TAB tracks (ours minus the baseline, per series). $n$: series both "
                r"cover; $p$: Wilcoxon signed-rank test; W/L: series won and lost by more than 0.01. " + SIGDIFF,
                "tab:tab-paired", "l r r I r r", ["Against", "$n$", r"\multicolumn{2}{c}{Difference}", "$p$", "W/L"], rows)


TRACK_NAMES = {"U": "TSB-AD-U", "M": "TSB-AD-M", "B": "mTSBench", "TU": "TAB-U", "TM": "TAB-M"}


def remedy():
    r = load("remedy")
    rows = []
    for new in ("f8_s0", "f8_avg"):
        rows.append(("group", f"{name(new)} against {name(r['tracks']['U']['pairs'][new]['old'])}"))
        for t, x in r["tracks"].items():
            p = x["pairs"][new]
            rows.append([TRACK_NAMES[t], str(p["n"]), num(p["mean_old"]["est"]), num(p["mean_new"]["est"]), diff_cell(p["diff"]),
                         ci_cell(p["diff"], sign=True), pval(p["p_wilcoxon"]), f"{p['wins']}\\,/\\,{p['losses']}"])
    write_table("results/remedy.tex",
                r"The join-aware pipeline against the frozen pipeline on the tracks both were run on, paired by series. These "
                r"runs are post-hoc: every track had been seen before Split and Align were made. Frozen, Join-aware: mean "
                r"VUS-PR\,\hib; $p$: Wilcoxon signed-rank test; W/L: series won and lost by more than 0.01. " + SIGDIFF + " " + LEGEND_HIB,
                "tab:remedy", "l r r r r I r r",
                ["Track", "$n$", "Frozen", "Join-aware", r"\multicolumn{2}{c}{Difference}", "$p$", "W/L"], rows)


# ---- appendix: fresh held-out data -------------------------------------------------------------------------
FRESH = ["const", "random", "var96", "cnn", "lstmad", "omnianomaly", "pca", "time_rcd_cw", "time_rcd_m", "axonad", "syntropic_cw"]


def path():
    r = load("path")["tracks"]
    keys = _by_mean(r["PA"], FRESH) + ["f2_s0", "f2_avg", "f8_s0", "f8_avg"]
    rows = []
    for k in keys:
        a, b = r["PA"]["methods"][k], r["PB"]["methods"][k]
        rows.append(_row(k, [num(a["mean"]["est"]), ci_cell(a["mean"]), num(b["mean"]["est"]), ci_cell(b["mean"])]))
    write_table("results/path.tex",
                rf"PATH ({r['PA']['n']} test sequences, data seen for the first time, protocol fixed before the run): mean "
                r"VUS-PR with its 95\% bootstrap interval, sorted by the same-cycle track. PATH-S: the prefix holds nominal "
                r"sequences of the test's drive cycle; PATH-M: of any cycle. Time-RCD-M reads the test sequence alone. "
                + SHADED + " " + LEGEND_HIB,
                "tab:path", "l r I r I",
                ["Method", r"\multicolumn{2}{c}{PATH-S\,\hib}", r"\multicolumn{2}{c}{PATH-M\,\hib}"], rows)
    rows = []
    for o in ("f8_s0", "f8_avg"):
        rows.append(("group", f"{name(o)} minus the other method"))
        for b in ("f2_s0" if o == "f8_s0" else "f2_avg", "const", "pca", "time_rcd_m", "axonad", "syntropic_cw", "time_rcd_cw"):
            cells = [name(b)]
            for t in ("PA", "PB"):
                x = r[t]["comparisons"][o][b]
                cells += [diff_cell(x["diff"]), ci_cell(x["diff"], sign=True), pval(x["p_wilcoxon"]), f"{x['wins']}\\,/\\,{x['losses']}"]
            rows.append(cells)
    write_table("results/path_paired.tex",
                r"Paired differences in VUS-PR on PATH (ours minus the other method, per series). $p$: Wilcoxon signed-rank "
                r"test; W/L: series won and lost by more than 0.01. " + SIGDIFF,
                "tab:path-paired", "l r I r r r I r r",
                [["", r"\multicolumn{4}{c}{PATH-S}", r"\multicolumn{4}{c}{PATH-M}"],
                 ["Against", r"\multicolumn{2}{c}{Difference}", "$p$", "W/L", r"\multicolumn{2}{c}{Difference}", "$p$", "W/L"]], rows)
    kinds = [k for k, n in r["PA"]["datasets"].items() if n > 1]
    label = {"brakingregen": "Regenerative braking", "extwind": "External wind", "torquereq": "Torque request"}
    rows = []
    for k in _by_mean(r["PA"], ["const", "pca", "axonad", "syntropic_cw", "time_rcd_cw"]) + ["f2_avg", "f8_avg"]:
        rows.append(_row(k, [num(r[t]["methods"][k]["by_dataset"][g]) for t in ("PA", "PB") for g in kinds]))
    write_table("results/path_kinds.tex",
                r"PATH by anomaly type: mean VUS-PR\,\hib{} over the sequences of each type ("
                + ", ".join(f"{label[g].lower()}: {r['PA']['datasets'][g]}" for g in kinds) + r"; the single pump-speed sequence is "
                r"left out). " + SHADED + " " + LEGEND_HIB,
                "tab:path-kinds", "l" + " r" * (2 * len(kinds)) + "",
                [[""] + [rf"\multicolumn{{{len(kinds)}}}{{c}}{{{t}}}" for t in ("PATH-S", "PATH-M")],
                 ["Method"] + [rf"\makecell{{{label[g].replace(' ', chr(92) * 2)}}}" for g in kinds] * 2], rows)


def real_machines():
    c = load("care")["tracks"]["CW"]
    farms = sorted(c["datasets"])
    keys = _by_mean(c, FRESH) + ["f2_s0", "f2_avg", "f8_s0", "f8_avg"]
    rows = []
    for k in keys:
        x = c["methods"][k]
        rows.append(_row(k, [str(x["n"]), num(x["mean"]["est"]), ci_cell(x["mean"])] + [num(x["by_dataset"].get(g)) for g in farms]))
    write_table("results/care.tex",
                rf"CARE ({c['n']} labelled events of real wind turbines, seen for the first time, protocol fixed before the "
                r"run): mean VUS-PR with its 95\% bootstrap interval and the mean per wind farm ("
                + ", ".join(f"{g}: {c['datasets'][g]} events" for g in farms) + r"). $n$: series covered; PCA and Time-RCD-M ran "
                r"out of memory on the others, so their means are over fewer series. " + SHADED + " " + LEGEND_HIB,
                "tab:care", "l r r I" + " r" * len(farms) + "",
                ["Method", "$n$", r"\multicolumn{2}{c}{" + VUS + "}"] + [f"Farm {g}" for g in farms], rows)
    rows = []
    for b in ("axonad", "syntropic_cw", "cnn", "lstmad", "f2_avg", "omnianomaly", "pca", "time_rcd_cw", "const"):
        x = c["comparisons"]["f8_avg"][b]
        rows.append([name(b), str(x["n"]), diff_cell(x["diff"]), ci_cell(x["diff"], sign=True), pval(x["p_wilcoxon"]), f"{x['wins']}\\,/\\,{x['losses']}"])
    write_table("results/care_paired.tex",
                r"Paired differences in VUS-PR on CARE: \oursJ{} minus the other method, per series. $n$: series both cover; "
                r"$p$: Wilcoxon signed-rank test; W/L: series won and lost by more than 0.01. " + SIGDIFF,
                "tab:care-paired", "l r r I r r", ["Against", "$n$", r"\multicolumn{2}{c}{Difference}", "$p$", "W/L"], rows)
    m = load("metropt")["tracks"]["MP"]
    sets = sorted(m["datasets"], reverse=True)
    label = {"M3": "MetroPT-3", "M2": "MetroPT2"}
    keys = _by_mean(m, [k for k in FRESH if k != "time_rcd_m"]) + ["f2_s0", "f2_avg", "f8_s0", "f8_avg"]
    rows = [_row(k, [num(m["methods"][k]["mean"]["est"])] + [num(m["methods"][k]["by_dataset"].get(g)) for g in sets]) for k in keys]
    write_table("results/metropt.tex",
                rf"MetroPT case study ({m['n']} reported compressor failures; too few for a test of significance): mean "
                r"VUS-PR\,\hib{} over all failures and per dataset (" + ", ".join(f"{label[g]}: {m['datasets'][g]}" for g in sets)
                + r"). Time-RCD-M ran out of memory on five of the six and is left out. " + SHADED + " " + LEGEND_HIB,
                "tab:metropt", "l r" + " r" * len(sets) + "", ["Method", "All"] + [label[g] for g in sets], rows)


# ---- appendix: ablations -----------------------------------------------------------------------------------
ABL = {
    "prior": [("ab_prior_base64", "No annotation model (no label margins, no frequent outliers)"),
              ("ab_prior_margins", "Label margins, no frequent outliers"),
              ("ab_big", "14M-parameter model, prior with intermittent activity")],
    "ensemble": [("f2_s1", "One model, seed 1"), ("f2_s2", "One model, seed 2"), ("f2_gate", "One model, intermittent-activity prior"),
                 ("ab_avg2", "Mean of two (seeds 0, 1)"), ("ab_avg3", "Mean of three (seeds 0, 1, 2)"),
                 ("f2_avg", r"Mean of four (\ours)"), ("f2_dist_half", r"Distilled into one model (\oursD)"),
                 ("f2_dist_half_s4", r"\oursD, second student seed")],
    "inference": [("ab_scale1", "Native resolution only"), ("ab_scales8", "Resolutions 1 to 8 only"), ("ab_pool_mean", "Block means only"),
                  ("ab_ref1", "1 reference"), ("ab_ref4", "4 references"), ("ab_refmean", "References combined by mean"),
                  ("ab_noprefix", "No prefix (references from the series itself)"), ("ab_notrust", "Prefix not trusted"),
                  ("ab_nocal", "No calibration"), ("ab_mean_ch", "Mean over channels"), ("f_s0", "No calibration, mean over channels"),
                  ("ab_d0", "Two-valued channels scored"), ("f3_s0", r"Few-level channels also left out$^\ddagger$")],
}
SPLITS = [("U", "eval", "U eval"), ("U", "tuning", "U tuning"), ("U", "spare", "U spare"), ("M", "eval", "M eval"), ("M", "tuning", "M tuning")]


def _abl_cell(v, key):
    x = v.get(key)
    if not x or x["n"] != x["of"] or "vs_base" not in x:
        return ["--", ""]
    d = x["vs_base"]["diff"]
    return [num(x["mean"]["est"]), "{\\scriptsize(" + diff_cell(d) + ")}"]


def ablations():
    a = {"U": load("ablation_U"), "M": load("ablation_M")}
    captions = {
        "prior": (r"Ablation of the prior. Each row retrains \oursone{} with one change and scores it with the frozen "
                  r"pipeline. The 14M-parameter model has width 384 and 8 layers."),
        "ensemble": r"Training seeds, model averaging and distillation, each compared with \oursone{} (seed 0).",
        "inference": (r"Ablation of the inference pipeline. Each row changes one rule of \oursone{} and keeps the model. "
                      r"$^\ddagger$: developed after the evaluation run."),
    }
    for which, entries in ABL.items():
        base = ["\\oursone"]
        for t, s, _ in SPLITS:
            base += [num(a[t]["values"][s]["f2_s0"]["mean"]["est"]), ""]
        rows = [("ours", base)]
        for key, label in entries:
            cells = [label]
            for t, s, _ in SPLITS:
                cells += _abl_cell(a[t]["values"][s], key)
            rows.append(cells)
        counts = ", ".join(f"{lab}: {a[t]['values'][s]['f2_s0']['n']}" for t, s, lab in SPLITS)
        write_table(f"ablations/{which}.tex",
                    captions[which] + r" Mean VUS-PR\,\hib{} per split of TSB-AD-U and TSB-AD-M, with the paired difference to "
                    rf"\oursone{{}} in parentheses (series: {counts}). Evaluation-split values of ablations were obtained after "
                    r"the evaluation run. In parentheses, " + SIGDIFF[0].lower() + SIGDIFF[1:] + r" \shadedword{Shaded} row: the "
                    r"reference entry. " + LEGEND_HIB,
                    f"tab:abl-{which}", "l" + " r I" * len(SPLITS) + "",
                    ["Variant"] + [rf"\multicolumn{{2}}{{c}}{{{lab}}}" for _, _, lab in SPLITS], rows)


def pipeline_baselines():
    r = load("pipeline")
    labels = {"time_rcd": "Time-RCD", "syntropic": "Syntropic", "tspulse_zs": "TSPulse"}
    par = lambda d: "{\\scriptsize(" + diff_cell(d) + ")}"
    rows = []
    for base in r["bases"]:
        x = r["values"][base]
        if "mean" not in x["base"]:
            continue
        cells = [labels[base], num(x["base"]["mean"]["est"])]
        for v in ("tp", "mr"):
            cells += [num(x[v]["mean"]["est"]), par(x[v]["vs_base"]["diff"])]
        for c in r["ours"]:
            p = x["ours_vs_mr"][c]
            cells += [diff_cell(p["diff"]), ci_cell(p["diff"], sign=True), pval(p["p_wilcoxon"])]
        rows.append(cells)
    ours = ", ".join(f"{name(c)}: {num(m['est'])}" for c, m in r["ours"].items())
    write_table("ablations/pipeline.tex",
                rf"Baselines inside the two steps of our pipeline that do not depend on the model, on TSB-AD-U ({r['n']} series; "
                r"run after the evaluation). As is: our run of the baseline (\cref{tab:main} quotes the value its authors published, 0.522 for Time-RCD). Trusted prefix: its prefix scores set to "
                r"the series minimum. Resolutions: in addition, scored at the six resolutions on block means and extremes, each "
                r"resolution scaled to $[0,1]$ and averaged. In parentheses: paired difference to the baseline as is. Last "
                rf"columns: our frozen entries ({ours}) minus the baseline with both steps, with its 95\% interval and Wilcoxon "
                r"$p$. Mean VUS-PR\,\hib. " + SIGDIFF + " " + LEGEND_HIB,
                "tab:abl-pipeline", "l r r I r I" + " r I r" * len(r["ours"]),
                ["Baseline", "As is", r"\multicolumn{2}{c}{Trusted prefix}", r"\multicolumn{2}{c}{Resolutions}"]
                + [x for c in r["ours"] for x in (rf"\multicolumn{{2}}{{c}}{{{name(c)} minus it}}", "$p$")], rows)


# ---- appendix: development studies -------------------------------------------------------------------------
def shifted():
    s = load("shifted")
    cols = [("al3g_s0", "Align"), ("f5_s0", r"\makecell{Split, all\\resolutions}"), ("f8_s0", r"\oursJone")]
    rows = []
    for track, label in (("SU", "Univariate"), ("SM", "Multivariate")):
        conds = s["tracks"][track]["conditions"]
        rows.append(("group", f"{label} ({next(iter(conds.values()))['n']} source series)"))
        for c in conds.values():
            what = f"{c['offset']} sd" + ("" if c["gain"] == 1 else f", spread $\\times$ {c['gain']:g}")
            vals = {"base": c["base"], **{k: c["cells"][k]["mean"] if k in c["cells"] else None for k, _ in cols}}
            rows.append([what, num(c["base_unmoved"]), num(c["base"])] + [num(vals[k]) for k, _ in cols])
    write_table("dev/shifted.tex",
                r"Injected changes of operating point (development data). The data after the prefix of TSB-AD tuning series is "
                r"moved by a multiple of the prefix standard deviation (sd), in every channel of a univariate series and in half "
                r"of the varying channels of a multivariate one; labels are unchanged. Mean VUS-PR\,\hib{} of the single model. "
                r"Unmoved: \oursone{} on the original series; the other columns are on the moved series. " + LEGEND_HIB,
                "tab:shifted", "l r r r r r", ["Move", "Unmoved", r"\oursone"] + [h for _, h in cols], rows)
    rows = []
    for split, label in (("U/tuning", "TSB-AD-U tuning"), ("U/spare", "TSB-AD-U spare"), ("M/tuning", "TSB-AD-M tuning")):
        x = s["natural"][split]
        for key in ("al3g_s0", "f7_s0", "f8_s0"):
            c = x["cells"].get(key)
            if c is None:
                continue
            v = c["vs_base"]
            rows.append([label, str(x["n"]), {"al3g_s0": "Align", "f7_s0": "Split", "f8_s0": r"\oursJone"}[key], num(x["base"]), num(c["mean"]),
                         diff_cell(v["diff"]), ci_cell(v["diff"], sign=True), str(v["changed"]), f"{v['wins']}\\,/\\,{v['losses']}"])
    write_table("dev/natural.tex",
                r"The same rules where prefix and test are one recording (unmoved TSB-AD development splits, single model). "
                r"Changed: series whose score differs at all; W/L: series won and lost by more than 0.01. " + SIGDIFF + " " + LEGEND_HIB,
                "tab:natural", "l r l r r r I r r",
                ["Split", "$n$", "Variant", r"\oursone\,\hib", r"Variant\,\hib", r"\multicolumn{2}{c}{Difference}", "Changed", "W/L"], rows)
    keys = [("g2_a", "g4_a", "Wider prior"), ("g2_c", "g4_c", "Self-scaled view"), ("g2_b", "g4_b", "Both")]
    o16u, o16m = s["tracks"]["SU"]["conditions"]["o16"], s["tracks"]["SM"]["conditions"]["o16"]
    hai = load("hai")["tables"]["dev"]["methods"]
    rows = []
    for g2, g4, label in [("base", "al3g_s0", r"\oursone{} (not retrained)")] + keys:
        c = lambda cond, k: cond["base"] if k == "base" else cond["cells"][k]["mean"] if k in cond["cells"] else None
        nat = lambda sp: s["natural"][sp]["base"] if g2 == "base" else s["natural"][sp]["cells"][g2]["mean"] if g2 in s["natural"][sp]["cells"] else None
        h = hai["f2_s0"]["mean"] if g2 == "base" else hai[g2]["mean"] if g2 in hai else None
        cells = [label, num(c(o16u, g2)), num(c(o16u, g4)), num(c(o16m, g4)), num(nat("U/tuning")), num(nat("U/spare")), num(nat("M/tuning")), num(h)]
        rows.append(("ours", cells) if g2 == "base" else cells)
    write_table("dev/retrain.tex",
                r"Retraining instead of changing the pipeline (development data, single models, mean VUS-PR\,\hib). Wider prior: "
                r"queries at another operating point than their reference are added to the prior as normal; Self-scaled view: "
                r"each query token also embeds the query scaled by its own median and spread. Shift columns: 16 prefix standard "
                r"deviations; +Align: with Align at inference. \shadedword{Shaded} row: the frozen model. " + LEGEND_HIB,
                "tab:retrain", "l r r r r r r r",
                [["", r"\multicolumn{2}{c}{Shift-U}", "Shift-M", r"\multicolumn{3}{c}{Unmoved}", "HAI"],
                 ["Model", "Frozen rules", "+Align", "+Align", "U tuning", "U spare", "M tuning", "Whole"]], rows)


def hai_tep():
    h = load("hai")["tables"]
    order = [("const", None), ("var96", None), ("pca", None), ("axonad", None), ("f2_s0", None), ("f2_avg", None),
             ("f5_s0", None), ("f7_s0", None), ("f8_s0", None), ("f8_avg", None)]
    rows = []
    for k, _ in order:
        cells = []
        for t in ("dev", "chunks_4096", "chunks_1024"):
            x = h[t]["methods"].get(k)
            cells += ["--", ""] if x is None else [num(x["mean"]), "{\\scriptsize(" + diff_cell(x["vs_base"]["diff"]) + ")}" if x.get("vs_base") else ""]
        rows.append(_row(k, cells))
    write_table("dev/hai.tex",
                r"HAI development track (industrial-control testbed; the prefix is a separate attack-free recording): mean "
                r"VUS-PR\,\hib, with the paired difference to \oursone{} in parentheses. Columns: the "
                rf"{h['dev']['n']} whole recordings, {h['chunks_4096']['n']} stretches of 4,096 points and {h['chunks_1024']['n']} "
                r"stretches of 1,024 points after the prefix. HAI was used to develop Split, so the values of the join-aware "
                r"entries are optimistic. In parentheses, "
                + SIGDIFF[0].lower() + SIGDIFF[1:] + " " + SHADED + " " + LEGEND_HIB,
                "tab:hai", "l r I r I r I",
                ["Method", r"\multicolumn{2}{c}{Whole}", r"\multicolumn{2}{c}{4,096 points}", r"\multicolumn{2}{c}{1,024 points}"], rows)
    t = load("tep")["tables"]["dev"]
    keys = sorted((k for k in ("const", "var96", "cnn", "pca", "axonad") if k in t["methods"]), key=lambda k: t["methods"][k]["mean"])
    rows = []
    for k in keys + ["f2_s0", "f2_avg", "f7_s0", "f8_s0", "f8_avg"]:
        x = t["methods"][k]
        v = x.get("vs_base")
        rows.append(_row(k, [num(x["mean"])] + ([diff_cell(v["diff"]), ci_cell(v["diff"], sign=True), pval(v["p_wilcoxon"]), f"{v['wins']}\\,/\\,{v['losses']}"] if v else ["", "", "", ""])))
    write_table("dev/tep.tex",
                rf"Tennessee Eastman development track ({t['n']} simulated runs of 960 points after a prefix of fault-free runs): "
                r"mean VUS-PR and the paired difference to \oursone. Five sixths of every test are anomalous, which compresses "
                r"all differences. $p$: Wilcoxon signed-rank test; W/L: series won and lost by more than 0.01. " + SIGDIFF + " "
                + SHADED + " " + LEGEND_HIB,
                "tab:tep", "l r r I r r", ["Method", VUS, r"\multicolumn{2}{c}{Difference to \oursone}", "$p$", "W/L"], rows)


def join():
    j = load("join")
    per = j["bins_per_window"]
    rows = []
    for k, x in sorted(j["by_resolution"].items(), key=lambda kv: int(kv[0])):
        b, a = x["before"], x["after"]
        rows.append([k, str(x["n"]), num(b["curve"][0]), num(b["level_far"]), diff_cell(b["excess"]), ci_cell(b["excess"], sign=True),
                     num(a["curve"][0]), num(a["level_far"]), diff_cell(a["excess"]), ci_cell(a["excess"], sign=True)])
    write_table("dev/join.tex",
                r"Score of normal points after the join, per resolution, on the whole HAI recordings (development data). "
                r"Time is measured in query windows at that resolution. First: mean score in the first "
                rf"$1/{per}$ window after the join; Later: mean score between one and {j['bin_edges_u'][-1]:g} windows; Excess: a "
                r"series' mean over the first window minus its mean later, averaged over the $n$ series, with its 95\% bootstrap "
                r"interval. " + SIGDIFF,
                "tab:join", "r r r r r I r r r I",
                [["", "", r"\multicolumn{4}{c}{\oursone{} (windows cross the join)}", r"\multicolumn{4}{c}{With Split}"],
                 ["Resolution", "$n$", "First", "Later", r"\multicolumn{2}{c}{Excess}", "First", "Later", r"\multicolumn{2}{c}{Excess}"]], rows)


# ---- appendix: other metrics and cost ----------------------------------------------------------------------
def metrics_cost():
    rows = []
    cols = ["VUS-PR", "AUC-PR", "VUS-ROC", "AUC-ROC", "Standard-F1"]
    for track in ("U", "M"):
        lb = load(f"leaderboard_{track}_eval")["rows"]
        rows.append(("group", f"TSB-AD-{track} evaluation split"))
        for k in ("f2_s0", "f2_avg"):
            rows.append(("ours", [name(k)] + [num(lb[k]["means"][c]) for c in cols]))
    write_table("results/metrics.tex",
                r"Other metrics of the frozen entries on the TSB-AD evaluation splits. F1 is the maximum over thresholds, "
                r"chosen with hindsight. All columns\,\hib. " + LEGEND_HIB,
                "tab:metrics", "l r r r r r", ["Entry"] + [c.replace("Standard-F1", "Best F1") for c in cols], rows)
    rows = []
    for track, label in (("U", "TSB-AD-U"), ("M", "TSB-AD-M")):
        lb = load(f"leaderboard_{track}_eval")["rows"]
        for k in ("f2_s0", "f2_avg"):
            rt = lb[k]["runtime"]
            rows.append([label, name(k), num(rt["mean_per_series"], 2), f"{rt['points_per_second']:,.0f}", f"{rt['peak_gpu_mb'] / 1024:.1f}"])
    ho = load("heldout")["tracks"]
    for track, label, keys in (("TU", "TAB-U", ["f2_s0", "f2_avg", "syntropic", "time_rcd", "tspulse_zs"]),
                               ("TM", "TAB-M", ["f2_s0", "f2_avg", "pca", "lstmad", "axonad", "omnianomaly", "time_rcd_m"])):
        for k in keys:
            c = ho[track]["methods"][k]["cost"]
            rows.append([label, name(k), num(c["mean_per_series"], 2), f"{c['points_per_second']:,.0f}",
                         "--" if c["peak_gpu_mb"] is None else f"{c['peak_gpu_mb'] / 1024:.1f}"])
    write_table("results/cost.tex",
                r"Inference cost on one RTX 4090: seconds per series and points per second for the detector run (for methods "
                r"trained per series, the training is included), and peak GPU memory. CPU methods (PCA) ran several series in "
                r"parallel. Lower is better in every column except points per second.",
                "tab:cost", "l l r r r", ["Track", "Method", r"s per series\,\lob", r"Points per s\,\hib", r"GPU GB\,\lob"], rows)



def training():
    """Cost and prior validation of every training run (results/analysis/training.json)."""
    runs = load("training")["runs"]
    labels = {"seed0": "Main prior, seed 0 (\\oursone)", "seed1": "Main prior, seed 1", "seed2": "Main prior, seed 2",
              "intermittent": "Prior with intermittent activity", "distilled": "Distilled (\\oursD)",
              "distilled_s4": "Distilled, second student seed", "base_prior_steps": "No annotation model",
              "margins_only": "Label margins, no frequent outliers", "large": "14M-parameter model"}
    rows = [[labels[k], f"{x['n_params']:,}", f"{x['steps']:,}", f"{x['samples'] / 1e6:.1f}M", f"{x['gpu_hours']:.2f}",
             f"{x['peak_gpu_mb'] / 1000:.1f}", num(x["ap"]), num(x["ap_shuffled_ref"])] for k, x in runs.items() if k in labels]
    write_table("impl/training.tex", "Training runs: cost on one RTX 4090 and point-level average precision (AP) on 4,096 held-out samples "
                "of each run's own prior, with the true reference and with an unrelated reference of the same mean and spread. "
                "The run with label margins only stopped on a time budget, hence its step count. AP values of different priors "
                "are not comparable.", "tab:training", "l r r r r r r r",
                ["Run", "Parameters", "Steps", "Samples", "GPU-hours\\,\\lob", "GPU GB\\,\\lob", "AP, true ref.\\,\\hib", "AP, unrelated ref."], rows)

def main():
    for f in (main_results, lambda: tsbad("U"), lambda: tsbad("M"), paired, lambda: by_dataset("U"), lambda: by_dataset("M"),
              mtsbench, tab, remedy, path, real_machines, ablations, pipeline_baselines, shifted, hai_tep, join, metrics_cost, training):
        f()
    print("tables written to paper/tables/")


if __name__ == "__main__":
    main()
