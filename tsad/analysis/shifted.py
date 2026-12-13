"""Operating-point shifts after the prefix: the frozen entry and the alignment candidates on the shifted tracks.

  python -m tsad.analysis.shifted

The shifted tracks (scripts/make_shifted.py, `resources.shifted`) are tuning series whose data after the prefix was
moved to another operating point; labels are unchanged. For each track and condition: the mean of the headline metric
of `study.shifted.base` and of every entry in `study.shifted.cells` that covers the condition, next to the base entry
on the same series before the move, and each cell's paired difference to the base entry on the moved series. For the
unmoved development splits in `study.shifted.natural`: each cell against the base entry, with the number of series
whose result changes at all (the alignment only acts on channels beyond its gate). Reads the metric cache only.
Writes results/analysis/shifted.{json,md}.
"""
import argparse

import numpy as np
import pandas as pd
from scipy.stats import wilcoxon

from .. import cache, cli, data
from . import _cells, _output, stats


def _paired(d, boot, margin) -> dict:
    """Paired per-series differences to the base entry: mean with its bootstrap interval, signed-rank p-value, how many
    series change at all, and wins and losses beyond the margin."""
    return {"diff": stats.bootstrap_mean(d, boot["n"], boot["seed"]), "p_wilcoxon": float(wilcoxon(d).pvalue) if np.any(d != 0) else 1.0,
            "changed": int((d != 0).sum()), "wins": int((d > margin).sum()), "losses": int((d < -margin).sum())}


def compute(config) -> dict:
    study, built = config["study"], config["resources"]["shifted"]
    spec, boot = study["shifted"], study["bootstrap"]
    tracks = {}
    for source, target in built["tracks"].items():
        listing = pd.read_csv(cache.ROOT / config["resources"]["tracks"][target]["file_lists"]["dev"])
        conditions = {}
        for key, rows in listing.groupby("condition", sort=False):
            names = rows["file_name"].tolist()
            base = _cells.headline(config, target, spec["base"], names, untrained_ok=True)
            if len(base) != len(names):
                continue
            before = _cells.headline(config, source, spec["base"], rows["source"].tolist(), untrained_ok=True)
            row = {"n": len(names), **built["conditions"][key], "base": float(base.mean()),
                   "base_unmoved": float(before.mean()) if len(before) == len(names) else None, "cells": {}}
            for cell in spec["cells"]:
                v = _cells.headline(config, target, cell, names, untrained_ok=True)
                if len(v) == len(names):
                    row["cells"][cell] = {"mean": float(v.mean()), "vs_base": _paired((v[names] - base[names]).values, boot, spec["win_margin"])}
            conditions[key] = row
        tracks[target] = {"source": source, "conditions": conditions}
    natural = {}
    for track, split in spec["natural"]:
        names = data.series_names(config, track, split, None)
        base = _cells.headline(config, track, spec["base"], names, untrained_ok=True)
        row = {"n": len(names), "base": float(base.mean()), "cells": {}}
        for cell in spec["cells"]:
            v = _cells.headline(config, track, cell, names, untrained_ok=True)
            if len(v) == len(names) == len(base):
                row["cells"][cell] = {"mean": float(v.mean()), "vs_base": _paired((v[names] - base[names]).values, boot, spec["win_margin"])}
        natural[f"{track}/{split}"] = row
    return {"headline": study["headline"], "unit": "fraction", "base": spec["base"], "cells": spec["cells"], "win_margin": spec["win_margin"],
            "channel_fraction": built["channel_fraction"], "tracks": tracks, "natural": natural, "names": study["names"]["detectors"]}


def render(r):
    f, name = (lambda x: "" if x is None else f"{x:.3f}"), (lambda c: r["names"].get(c, c))
    print("# Operating-point shifts after the prefix\n")
    print(f"Mean {r['headline']}. Moved series are tuning series whose data after the prefix was moved by `offset` prefix standard "
          f"deviations, its spread around the prefix mean multiplied by `gain` (every channel of a univariate series, "
          f"{r['channel_fraction']:.0%} of the varying channels of a multivariate one); labels are unchanged. In brackets: paired "
          f"difference to {name(r['base'])} on the moved series, * where the Wilcoxon signed-rank p-value is below 0.05.\n")
    for track, t in r["tracks"].items():
        cells = [c for c in r["cells"] if any(c in x["cells"] for x in t["conditions"].values())]
        print(f"## Track {track} (from the tuning split of {t['source']})\n")
        print("| Offset | Gain | Series | Base entry, before the move | Base entry | " + " | ".join(name(c) for c in cells) + " |")
        print("|---|---|---|---|---|" + "---|" * len(cells))
        for x in t["conditions"].values():
            shown = []
            for c in cells:
                if c in x["cells"]:
                    b = x["cells"][c]["vs_base"]
                    shown.append(f"{f(x['cells'][c]['mean'])} ({b['diff']['est']:+.3f}{'*' if b['p_wilcoxon'] < 0.05 else ''})")
                else:
                    shown.append("")
            print(f"| {x['offset']} | {x['gain']} | {x['n']} | {f(x['base_unmoved'])} | {f(x['base'])} | " + " | ".join(shown) + " |")
        print()
    print("## Unmoved development splits\n")
    print(f"Each candidate against {name(r['base'])}; `changed` counts the series whose result differs at all.\n")
    print(f"| Split | Series | Base entry | Candidate | Mean | Difference | 95% CI | p | Changed | Wins / losses (beyond {r['win_margin']}) |")
    print("|---|---|---|---|---|---|---|---|---|---|")
    for split, x in r["natural"].items():
        for c, v in x["cells"].items():
            b = v["vs_base"]
            print(f"| {split} | {x['n']} | {f(x['base'])} | {name(c)} | {f(v['mean'])} | {b['diff']['est']:+.4f} | {b['diff']['lo']:+.4f} to "
                  f"{b['diff']['hi']:+.4f} | {b['p_wilcoxon']:.4f} | {b['changed']} | {b['wins']} / {b['losses']} |")


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--set", dest="overrides", action="append", default=[])
    config = cli.load_config(overrides=parser.parse_args().overrides)
    _output.save("shifted", compute(config), render, fenced=False, extra_meta={"metrics": config["metrics"]})


if __name__ == "__main__":
    main()
