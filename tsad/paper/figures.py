"""Every figure of the paper: the data figures, plotted from results/analysis/*.json, and the drawn main figure.

  python -m tsad.paper.figures

Writes paper/figures/<name>.pdf at the true column or page width, and results/previews/<name>.{png,json} (a preview
and the plotted values). Holds layout only; no value is typed here.
"""
import numpy as np

from . import overview
from .style import (C_BASE, C_GRID, C_NAIVE, C_NEG, C_OURS, C_TEXT, C_VARIANT, COLUMN, FULL, load, name, save, setup)

plt = setup()
GROUP_A, GROUP_B = "#4A5568", "#B8C0CC"   # two tracks side by side (not methods)


def _grid(ax, axis="y"):
    ax.grid(axis=axis, color=C_GRID, lw=0.5)
    ax.set_axisbelow(True)


def _mean(x):
    m = x["mean"]
    return (m["est"], m["lo"], m["hi"]) if isinstance(m, dict) else (m, None, None)


# ---- Figure 1: teaser --------------------------------------------------------------------------------------
def teaser():
    pu, pm, mb, ho, pa = load("published_U_eval"), load("published_M_eval"), load("mtsbench"), load("heldout"), load("path")["tracks"]
    def best_other(methods, extra=None):
        pool = {k: v["mean"] if not isinstance(v["mean"], dict) else v["mean"]["est"] for k, v in methods.items() if not v.get("ours")}
        pool.update(extra or {})
        k = max(pool, key=pool.get)
        return k, pool[k]
    ci = lambda x: (x["est"], x["lo"], x["hi"])
    left = [("TSB-AD-U", best_other(pu["methods"]), ci(pu["methods"]["f2_avg"]["ci"])),
            ("TSB-AD-M", best_other(pm["methods"]), ci(pm["methods"]["f2_avg"]["ci"])),
            ("mTSBench", best_other(mb["methods"], {k: v["mean"] for k, v in mb["reruns"].items()}), ci(mb["methods"]["f2_avg"]["ci"])),
            ("TAB-U", best_other(ho["tracks"]["TU"]["methods"]), ci(ho["tracks"]["TU"]["methods"]["f2_avg"]["mean"]))]
    right = []
    for label, t in (("TAB-M", ho["tracks"]["TM"]["methods"]), ("PATH-S", pa["PA"]["methods"]), ("PATH-M", pa["PB"]["methods"])):
        others = {k: v for k, v in t.items() if not v.get("ours") and not k.startswith(("f2", "f3", "f4", "f8")) and k not in ("const", "random")}
        right.append((label, t["const"]["mean"]["est"], best_other(others), ci(t["f2_avg"]["mean"]), ci(t["f8_avg"]["mean"])))

    fig, (a, b) = plt.subplots(1, 2, figsize=(COLUMN, 1.85), gridspec_kw={"wspace": 0.22, "width_ratios": [4, 3.4]})
    x, w = np.arange(len(left)), 0.36
    a.bar(x - w / 2, [o[1] for _, o, _ in left], w, color=C_BASE, label="Best other method")
    a.bar(x + w / 2, [m[0] for *_, m in left], w, color=C_OURS, label="ICAD (ours)",
          yerr=[[m[0] - m[1] for *_, m in left], [m[2] - m[0] for *_, m in left]], error_kw={"lw": 0.6, "ecolor": C_TEXT})
    for i, (_, (k, v), _) in enumerate(left):
        a.text(i - w / 2, 0.02, name(k), ha="center", va="bottom", fontsize=6.3, color="white", rotation=90)
    a.set_xticks(x, [{"TSB-AD-U": "TSB-\nAD-U", "TSB-AD-M": "TSB-\nAD-M", "mTSBench": "mTS-\nBench", "TAB-U": "TAB-\nU"}[l] for l, *_ in left])
    a.set_ylabel("VUS-PR")
    a.set_ylim(0, 0.95)
    a.set_title("(a) Four benchmarks", loc="left", pad=3)
    _grid(a)
    # (b): three bars per track, each named inside it; the constant score is a dashed level, not a fourth bar
    x, w = np.arange(len(right)), 0.27
    b.bar(x - w, [r[2][1] for r in right], w, color=C_BASE)
    b.bar(x, [r[3][0] for r in right], w, color=C_OURS)
    b.bar(x + w, [r[4][0] for r in right], w, color=C_VARIANT,
          yerr=[[r[4][0] - r[4][1] for r in right], [r[4][2] - r[4][0] for r in right]], error_kw={"lw": 0.6, "ecolor": C_TEXT})
    for i, r in enumerate(right):
        b.plot([i - 1.5 * w, i + 1.5 * w], [r[1], r[1]], color="#1A202C", lw=0.9, ls=(0, (2, 1.5)), zorder=10)
        b.text(i - w, 0.02, name(r[2][0]), ha="center", va="bottom", fontsize=5.6, color="white", rotation=90)
        b.text(i, 0.02, "ICAD", ha="center", va="bottom", fontsize=5.6, color="white", rotation=90)
        b.text(i + w, 0.02, "ICAD-J", ha="center", va="bottom", fontsize=5.6, color="#1A202C", rotation=90)
    b.set_xticks(x, [r[0].replace("-", "-\n") for r in right])
    b.set_ylim(0, 0.95)
    b.set_title("(b) Separate prefix, short tests", loc="left", pad=3)
    _grid(b)
    handles = [plt.Rectangle((0, 0), 1, 1, color=c) for c in (C_BASE, C_OURS, C_VARIANT)]
    handles.append(plt.Line2D([0], [0], color="#1A202C", lw=0.9, ls=(0, (2, 1.5))))
    fig.legend(handles, ["Best other method", "ICAD, frozen (ours)", "ICAD-J (ours)", "Constant score"], loc="lower center",
               bbox_to_anchor=(0.5, 0.97), ncol=4, frameon=False, handlelength=1.2, columnspacing=0.6, handletextpad=0.35)
    save(fig, "fig_teaser", COLUMN, {
        "a": [{"track": l, "best_other": name(k), "best_other_value": v, "icad": m[0], "icad_lo": m[1], "icad_hi": m[2]} for l, (k, v), m in left],
        "b": [{"track": l, "constant": c, "best_other": name(o[0]), "best_other_value": o[1], "icad": f[0], "icad_j": j[0], "icad_j_lo": j[1],
               "icad_j_hi": j[2]} for l, c, o, f, j in right]})


# ---- Figure 3: ablations -----------------------------------------------------------------------------------
ABLATIONS = [("Prior", [("ab_prior_base64", "No annotation model"), ("ab_prior_margins", "No frequent outliers"), ("ab_big", "5$\\times$ larger model")]),
             ("Pipeline", [("ab_scale1", "Native resolution only"), ("ab_scales8", "Resolutions 1–8 only"), ("ab_noprefix", "No prefix"),
                           ("ab_ref1", "1 reference, not 16"), ("ab_refmean", "Mean over references"), ("ab_notrust", "Prefix not trusted"),
                           ("ab_nocal", "No calibration"), ("ab_mean_ch", "Mean over channels")]),
             ("Models", [("f2_avg", "Mean of four (ICAD)"), ("f2_dist_half", "Four distilled into one")])]


def ablation():
    a = {"U": load("ablation_U")["values"]["eval"], "M": load("ablation_M")["values"]["eval"]}
    rows, plotted = [], []
    for group, items in ABLATIONS:
        rows.append((group, None))
        rows += [(label, key) for key, label in items]
    fig, ax = plt.subplots(figsize=(COLUMN, 3.0))
    y, h, ticks = 0, 0.36, []
    for label, key in rows:
        if key is None:
            ax.text(-0.262, y, label, fontsize=7.2, fontweight="bold", color=C_TEXT, va="center", ha="left")
            ticks.append((y, ""))
        else:
            for t, off, colour in (("U", -h / 2, GROUP_A), ("M", h / 2, GROUP_B)):
                x = a[t].get(key)
                if not x or "vs_base" not in x or x["n"] != x["of"]:
                    continue
                d = x["vs_base"]["diff"]
                sig = d["lo"] > 0 or d["hi"] < 0
                ax.barh(y + off, d["est"], h, color=colour, alpha=1.0 if sig else 0.45)
                ax.plot([d["lo"], d["hi"]], [y + off] * 2, color="#1A202C", lw=0.5)
                plotted.append({"variant": label, "track": t, **{k: d[k] for k in ("est", "lo", "hi")}})
            ticks.append((y, label))
        y += 1
    ax.axvline(0, color=C_TEXT, lw=0.6)
    ax.set_yticks([t for t, _ in ticks], [l for _, l in ticks])
    ax.tick_params(axis="y", length=0, labelsize=7)
    ax.invert_yaxis()
    ax.set_xlim(-0.265, 0.06)
    ax.set_xlabel("Change in VUS-PR against ICAD-1")
    _grid(ax, "x")
    handles = [plt.Rectangle((0, 0), 1, 1, color=c) for c in (GROUP_A, GROUP_B)]
    fig.legend(handles, ["TSB-AD-U evaluation", "TSB-AD-M evaluation"], loc="lower center", bbox_to_anchor=(0.5, 0.97), ncol=2,
               frameon=False, handlelength=1.0, columnspacing=1.2)
    save(fig, "fig_ablation", COLUMN, {"bars": plotted})


# ---- Figure 4: the join ------------------------------------------------------------------------------------
def join():
    j, h = load("join"), load("hai")["tables"]
    edges = np.array(j["bin_edges_u"])
    mid = (edges[:-1] + edges[1:]) / 2
    fine = [k for k in sorted(j["by_resolution"], key=int) if int(k) <= 8]
    fig, (a, b) = plt.subplots(1, 2, figsize=(COLUMN, 1.7), gridspec_kw={"wspace": 0.42})
    plotted = {"a": {}, "b": {}}
    for which, colour, label in (("before", C_BASE, "Windows cross the join"), ("after", C_OURS, "With Split")):
        ratio = np.array([[np.nan if v is None else v / j["by_resolution"][k][which]["level_far"] for v in j["by_resolution"][k][which]["curve"]]
                          for k in fine])
        for row in ratio:
            a.plot(mid, row, color=colour, lw=0.5, alpha=0.4)
        a.plot(mid, np.nanmean(ratio, axis=0), color=colour, lw=1.6, marker="o", ms=2.2, mec="white", mew=0.3, label=label)
        plotted["a"][which] = {"u": mid.tolist(), "mean_ratio": np.nanmean(ratio, axis=0).tolist(), "resolutions": fine}
    a.axvline(1, color=C_TEXT, lw=0.5, ls=(0, (2, 2)))
    a.axhline(1, color=C_TEXT, lw=0.4)
    a.set_xlabel("Windows since the join")
    a.set_ylabel("Score of normal points\n(relative to later level)")
    a.set_title("(a) Excess after the join", loc="left", pad=3)
    lo_y, hi_y = a.get_ylim()
    a.set_ylim(lo_y, hi_y + 0.42 * (hi_y - lo_y))
    a.legend(frameon=False, loc="upper right", bbox_to_anchor=(1.04, 1.0), handlelength=1.2, borderaxespad=0.1)
    _grid(a)
    lengths = [("dev", "Whole"), ("chunks_4096", "4,096"), ("chunks_1024", "1,024")]
    lines = [("var96", C_NAIVE, (0, (3, 1.6)), 1.0), ("axonad", C_BASE, "-", 1.0), ("f2_avg", C_OURS, "-", 1.8), ("f8_avg", C_VARIANT, "-", 1.8)]
    for key, colour, ls, lw in lines:
        ys = [h[t]["methods"][key]["mean"] for t, _ in lengths]
        b.plot(range(3), ys, color=colour, ls=ls, lw=lw, marker="o", ms=2.6, mec="white", mew=0.3,
               label=name(key) + (" (ours)" if key.startswith("f") else ""))
        plotted["b"][name(key)] = dict(zip([l for _, l in lengths], ys))
    b.set_xticks(range(3), [l for _, l in lengths])
    b.set_xlim(-0.25, 2.25)
    b.set_ylim(0.3, 1.12)
    b.set_xlabel("Test length (points)")
    b.set_ylabel("VUS-PR")
    b.set_title("(b) Shorter tests, HAI", loc="left", pad=3)
    b.legend(frameon=False, loc="upper left", bbox_to_anchor=(-0.02, 1.02), handlelength=1.4, ncol=2, columnspacing=0.6, borderaxespad=0.1,
             handletextpad=0.4, fontsize=5.6)
    _grid(b)
    save(fig, "fig_join", COLUMN, plotted)


# ---- Figure 5: fresh held-out data -------------------------------------------------------------------------
def fresh():
    p, c = load("path")["tracks"], load("care")["tracks"]["CW"]
    tracks = [("PATH-S", p["PA"]["methods"]), ("PATH-M", p["PB"]["methods"]), ("CARE", c["methods"])]
    entries = [("time_rcd_cw", "#E3B98E", "^"), ("axonad", C_BASE, "D"), ("syntropic_cw", "#A8611F", "s"),
               ("f2_avg", C_OURS, "o"), ("f8_avg", C_VARIANT, "o")]
    fig, ax = plt.subplots(figsize=(COLUMN, 1.85))
    width, plotted = 0.15, []
    for i, (key, colour, marker) in enumerate(entries):
        for t, (label, methods) in enumerate(tracks):
            x = methods.get(key)
            if x is None:
                continue
            est, lo, hi = _mean(x)
            xpos = t + (i - (len(entries) - 1) / 2) * width
            ours = key.startswith("f")
            ax.errorbar(xpos, est, yerr=[[est - lo], [hi - est]], fmt=marker, color=colour, ms=4.8 if ours else 3.8, mec="white", mew=0.3,
                        lw=0.7, capsize=0, label=(name(key) + (" (ours)" if ours else "")) if t == 0 else None, zorder=3 if ours else 2)
            plotted.append({"track": label, "method": name(key), "n": x["n"], "est": est, "lo": lo, "hi": hi})
    for t in range(len(tracks)):
        const = tracks[t][1]["const"]["mean"]["est"]
        ax.plot([t - 0.45, t + 0.45], [const] * 2, color=C_NAIVE, lw=0.6, ls=(0, (3, 1.6)), zorder=1)
    ax.set_xticks(range(len(tracks)), [l for l, _ in tracks])
    ax.set_xlim(-0.5, len(tracks) - 0.5)
    ax.set_ylabel("VUS-PR")
    _grid(ax)
    hs, ls = ax.get_legend_handles_labels()
    hs.insert(0, plt.Line2D([], [], color=C_NAIVE, lw=0.6, ls=(0, (3, 1.6))))
    ls.insert(0, "Constant score")
    fig.legend(hs, ls, loc="lower center", bbox_to_anchor=(0.5, 0.96), ncol=3, frameon=False, handlelength=0.8,
               columnspacing=0.8, handletextpad=0.2)
    save(fig, "fig_fresh", COLUMN, {"points": plotted})


def main():
    for f in (teaser, ablation, join, fresh):
        f()
    overview.main()
    print("figures written to paper/figures/, previews to results/previews/")


if __name__ == "__main__":
    main()
