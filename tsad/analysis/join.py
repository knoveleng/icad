"""Score of normal points against the time since the end of the prefix, per resolution (Theorem 1 of the write-up).

  python -m tsad.analysis.join

Theorem 1 says that a query window which starts inside the prefix and ends after it compares data from both recordings
with the reference, so normal points less than one window (query length x resolution) after the join get a raised
score, and that scoring the two sides apart removes this. Measured here on the series of `study.join.split` of track
`study.join.track`: for the entry `before` and the entry `after` (the same model with the rule), at every resolution
k, the score of a resolution (calibrated, combined over channels as the detector does) on the points after the prefix
whose block of k points holds no labelled anomaly, averaged in bins of the time since the join in units of one window,
u = t / (query length x k). `excess` is a series' mean over u < 1 minus its mean over 1 <= u < `max_u`.

Unlike the other analyses this one runs the model (the cache holds final scores only, not one track per resolution):
about a minute per series on the GPU. Development data only. Writes results/analysis/join.{json,md}.
"""
import argparse

import numpy as np

from .. import cli, data, detector
from . import _output, stats


def _tracks(config, cell, track, series):
    det, params = detector.build(config, cell, track)
    if params["checkpoint_digest"] not in det._loaded:
        det._loaded[params["checkpoint_digest"]] = det._load(params)
    model, R, L, K = det._loaded[params["checkpoint_digest"]]
    values = series.data
    keep = [c for c in range(values.shape[1]) if len(np.unique(values[:, c])) >= params.get("min_distinct", 0)]
    values = values[:, keep] if keep else values
    cli._seed(config["run"]["seed"])
    power = params.get("channel_power", 1)
    return L, {k: (channels ** power).mean(axis=0) ** (1 / power)
               for k, channels in det._channel_tracks(model, R, L, K, values, series.train_len, params)}


def compute(config) -> dict:
    study = config["study"]
    spec, boot = study["join"], study["bootstrap"]
    edges = np.linspace(0, spec["max_u"], spec["max_u"] * spec["bins_per_window"] + 1)
    names = data.series_names(config, spec["track"], spec["split"], None)
    curves, excess = {}, {}
    for name in names:
        series = data.load(config, spec["track"], name, "full")
        for which in ("before", "after"):
            L, tracks = _tracks(config, spec[which], spec["track"], series)
            for k, score in tracks.items():
                n = len(score)
                normal = series.label[:n * k].reshape(n, k).max(axis=1) == 0
                u = (np.arange(n) * k - series.train_len) / (L * k)
                ok = normal & (u >= 0) & (u < spec["max_u"])
                if not (ok & (u < 1)).any() or not (ok & (u >= 1)).any():
                    continue
                which_bin = np.digitize(u[ok], edges) - 1
                row = [float(score[ok][which_bin == b].mean()) if (which_bin == b).any() else None for b in range(len(edges) - 1)]
                curves.setdefault(str(k), {}).setdefault(which, {})[name] = row
                excess.setdefault(str(k), {}).setdefault(which, {})[name] = float(score[ok & (u < 1)].mean() - score[ok & (u >= 1)].mean())
    out = {}
    for k, both in curves.items():
        shared = sorted(set(both.get("before", {})) & set(both.get("after", {})))
        if not shared:
            continue
        out[k] = {"n": len(shared)}
        for which in ("before", "after"):
            rows = np.array([[np.nan if v is None else v for v in both[which][s]] for s in shared], dtype=float)
            e = np.array([excess[k][which][s] for s in shared])
            out[k][which] = {"curve": [None if np.isnan(c).all() else float(np.nanmean(c)) for c in rows.T],
                             "excess": stats.bootstrap_mean(e, boot["n"], boot["seed"]),
                             "level_far": float(np.nanmean(rows[:, spec["bins_per_window"]:]))}
    return {"track": spec["track"], "split": spec["split"], "before": spec["before"], "after": spec["after"], "unit": "score",
            "bin_edges_u": edges.tolist(), "bins_per_window": spec["bins_per_window"], "series": len(names),
            "by_resolution": out, "names": study["names"]["detectors"]}


def render(r):
    f = lambda x: "" if x is None else f"{x:.4f}"
    print("# Score of normal points against the time since the prefix ended\n")
    print(f"Track {r['track']}, split {r['split']} ({r['series']} series; development data). Before: {r['names'].get(r['before'], r['before'])}. "
          f"After: {r['names'].get(r['after'], r['after'])}. Scores are those of one resolution, on points without a labelled "
          "anomaly; u is the time since the join in units of one query window at that resolution. Theorem 1 predicts a raised "
          "score for u < 1 before the rule and none after it.\n")
    print("## Excess: mean score for u < 1 minus mean score for u >= 1, averaged over series\n")
    print("| Resolution | Series | Level for u >= 1, before | Excess before | 95% CI | Level for u >= 1, after | Excess after | 95% CI |")
    print("|---|---|---|---|---|---|---|---|")
    for k, x in sorted(r["by_resolution"].items(), key=lambda kv: int(kv[0])):
        b, a = x["before"], x["after"]
        print(f"| {k} | {x['n']} | {f(b['level_far'])} | {b['excess']['est']:+.4f} | {b['excess']['lo']:+.4f} to {b['excess']['hi']:+.4f} | "
              f"{f(a['level_far'])} | {a['excess']['est']:+.4f} | {a['excess']['lo']:+.4f} to {a['excess']['hi']:+.4f} |")
    print("\n## Mean score per bin of u\n")
    e = r["bin_edges_u"]
    head = [f"{e[i]:.2f}" for i in range(0, len(e) - 1)]
    print("| Resolution | Entry |" + "".join(f" {h} |" for h in head))
    print("|---|---|" + "---|" * len(head))
    for k, x in sorted(r["by_resolution"].items(), key=lambda kv: int(kv[0])):
        for which in ("before", "after"):
            print(f"| {k} | {which} |" + "".join(f" {f(v)} |" for v in x[which]["curve"]))


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--set", dest="overrides", action="append", default=[])
    config = cli.load_config(overrides=parser.parse_args().overrides)
    _output.save("join", compute(config), render, fenced=False)


if __name__ == "__main__":
    main()
