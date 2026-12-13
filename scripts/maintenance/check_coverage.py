"""Offline check that `experiments` regenerate exactly what the stored analyses read, and nothing more.

  python scripts/maintenance/check_coverage.py              # every stored analysis
  python scripts/maintenance/check_coverage.py hai remedy   # some of them

Each stored results/analysis/<name>.json is recomputed in-process from its recorded command (meta.command) while
the metric-cache lookups are recorded; nothing is written and nothing is scored. Then, against the metric keys of
every cell of every experiment:

  not covered   cached entries an analysis reads that no experiment would produce: a fresh run of every experiment
                would lose them (grouped by detector, track and region)
  not cached    series an experiment lists that are not in the cache: running the experiments would add results
                (a known failure, such as a series out of memory, shows here)

Analyses that run the model (`study.check.skip`) are left out. Analyses in `study.check.development` also list
development entries (training pilots, partial runs) that no experiment reproduces: their uncovered entries are
reported, not counted. Exit status 1 if anything else is not covered.
"""
import argparse
import collections
import contextlib
import io
import json
import runpy
import shlex
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path[:0] = [str(ROOT), str(ROOT / "scripts")]

import run as runner  # noqa: E402  scripts/run.py
from tsad import cache, cli  # noqa: E402
from tsad.analysis import _output  # noqa: E402


def recorded_reads(command):
    """metric key -> (detector, track, region, series path) for every lookup the analysis makes that hits the cache."""
    score_of, track_of, path_of, hits = {}, {}, {}, {}
    score_key, metrics_key, digest_of, has = cli.score_key, cli.metrics_key, cache.content_digest, cache.has_metrics

    def rec_digest(path):
        d = digest_of(path)
        path_of[d] = str(Path(path).relative_to(ROOT)) if Path(path).is_absolute() else str(path)
        return d

    def rec_score(config, det, params, digest, region):
        k = score_key(config, det, params, digest, region)
        score_of[k] = (det, region, digest)
        return k

    def rec_metrics(config, s_key, track=None):
        k = metrics_key(config, s_key, track)
        track_of[k] = (s_key, track)
        return k

    def rec_has(k):
        found = has(k)
        if found and k in track_of:
            s_key, track = track_of[k]
            det, region, digest = score_of.get(s_key, ("?", "?", None))
            hits[k] = (det, track, region, path_of.get(digest, "?"))
        return found

    args = shlex.split(command)
    module = args[2] if args[:2] == ["python", "-m"] else None
    if module is None:
        raise ValueError(f"not a module command: {command}")
    cli.score_key, cli.metrics_key, cache.content_digest, cache.has_metrics = rec_score, rec_metrics, rec_digest, rec_has
    save, sys.argv = _output.save, [module, *args[3:]]
    _output.save = lambda *a, **k: None
    try:
        with contextlib.redirect_stdout(io.StringIO()):
            runpy.run_module(module, run_name="__main__", alter_sys=True)
    finally:
        cli.score_key, cli.metrics_key, cache.content_digest, cache.has_metrics = score_key, metrics_key, digest_of, has
        _output.save = save
    return hits


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("names", nargs="*", help="stored analyses to check (default: all)")
    args = parser.parse_args()
    config = cli.load_config()
    skip = set(config["study"]["check"]["skip"])
    development = set(config["study"]["check"].get("development", []))

    declared = {}  # metric key -> (experiment, cell)
    for name in config["experiments"]:
        for cell in runner.cells(config, name):
            try:
                for series, k in runner.series_keys(config, cell).items():
                    declared.setdefault(k, (name, cell, series))
            except FileNotFoundError:
                print(f"untrained checkpoint: {name} {cell}")
    print(f"{len(declared)} series-cells declared by {len(config['experiments'])} experiments")

    uncovered_total = 0
    for stored in sorted((ROOT / "results" / "analysis").glob("*.json")):
        meta = json.loads(stored.read_text())["meta"]
        if args.names and stored.stem not in args.names or meta["analysis"] in skip or stored.stem in skip:
            continue
        hits = recorded_reads(meta["command"])
        uncovered = collections.Counter((d, t, r) for k, (d, t, r, _) in hits.items() if k not in declared)
        if stored.stem not in development:
            uncovered_total += sum(uncovered.values())
        print(f"{stored.stem}: reads {len(hits)} cached entries, {sum(uncovered.values())} not covered"
              + (" (development entries, not counted)" if stored.stem in development and uncovered else "")
              + "".join(f"\n    {d} on {t} ({r}): {n}" for (d, t, r), n in sorted(uncovered.items())))

    not_cached = collections.defaultdict(list)
    for k, (name, cell, series) in declared.items():
        if not cache.has_metrics(k):
            not_cached[(name, cell)].append(series)
    print(f"\nnot cached: {sum(map(len, not_cached.values()))} series in {len(not_cached)} cells"
          + "".join(f"\n    {name}: {' '.join(cell)}: {len(s)}, e.g. {s[0]}" for (name, cell), s in sorted(not_cached.items())))
    print(f"\n{uncovered_total} entries not covered outside the development analyses")
    sys.exit(1 if uncovered_total else 0)


if __name__ == "__main__":
    main()
