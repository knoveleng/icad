"""Run experiments: the cells of `experiments.<name>` in config/default.yaml, then the analyses that report them.

  python scripts/run.py --list                         # experiments, what each runs, and how much is cached
  python scripts/run.py heldout_tab                    # score every missing series of each cell, then the analyses
  python scripts/run.py heldout_tab --check            # cache only: report missing series, run nothing (exit 1 if any)
  python scripts/run.py all --check                    # every experiment
  python scripts/run.py mtsbench --only f2_s0,f2_avg   # a subset of the detectors
  python scripts/run.py train [run ...]                # the training runs of `recipes` that are not finished
  python scripts/run.py train --check                  # each recipe against its finished run's run_config.json

A cell is one detector on one split of one track at one region; each is one `python -m tsad.cli run` invocation, so
scores are cached per series and a finished cell costs nothing. Workers, memory limits and the Python environment of
each detector come from `runner`. A failed series is reported and the run continues; the command exits with status 1
if any series failed or any analysis failed. `--set dotted.path=value` is passed on to every invocation.
"""
import argparse
import json
import os
import resource
import shlex
import subprocess
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from tsad import cache, cli, data, detector  # noqa: E402


# --- what an experiment holds ---------------------------------------------------------------------------------

def cells(config, name, only=None):
    """(detector, track, split, region) of experiment `name`, in the order listed."""
    out = []
    for group in config["experiments"][name]["cells"]:
        for track in group["tracks"]:
            for split in group["splits"]:
                for det in group["detectors"]:
                    if only is None or det in only:
                        out.append((det, track, split, group.get("region", "full")))
    return out


def limit(config, det, track):
    """First N series of a cell: the runner's limit for this detector and track, or a smaller --set run.limit."""
    found = [n for n in (config["runner"].get("limits", {}).get(det, {}).get(track), config["run"]["limit"]) if n]
    return min(found) if found else None


def series_keys(config, cell):
    """series name -> metric cache key of one cell; raises FileNotFoundError for an entry whose checkpoint is missing."""
    det, track, split, region = cell
    _, params = detector.build(config, det, track)
    out = {}
    for n in data.series_names(config, track, split, limit(config, det, track)):
        digest = cache.content_digest(data.series_path(config, track, n))
        out[n] = cli.metrics_key(config, cli.score_key(config, det, params, digest, region), track)
    return out


def missing(config, cell):
    """(series without cached metrics, total), or None if the detector's checkpoint is not trained."""
    try:
        keys = series_keys(config, cell)
    except FileNotFoundError:
        return None
    return [n for n, k in keys.items() if not cache.has_metrics(k)], len(keys)


# --- how a cell runs ------------------------------------------------------------------------------------------

def environment(config, det):
    """(python executable, extra environment variables, open-file limit) for a detector."""
    r = config["runner"]
    for env in r.get("environments", {}).values():
        if det in env["detectors"]:
            return env["python"], {k: str(v) for k, v in env.get("variables", {}).items()}, env.get("open_files")
    return sys.executable, {}, None


def workers(config, det, track):
    r = config["runner"]
    n = r["track_workers"].get(track, r["workers"])
    return min(n, r.get("detector_workers", {}).get(det, n))


def run_cell(config, cell, overrides, retries):
    """One tsad.cli invocation (again, up to `retries` times, while series fail). Returns the failed series' message."""
    det, track, split, region = cell
    python, variables, open_files = environment(config, det)
    command = [python, "-W", "ignore", "-m", "tsad.cli", "run", "--set", f"run.detector={det}", "--set", f"run.track={track}",
               "--set", f"run.split={split}", "--set", f"run.region={region}", "--set", f"run.workers={workers(config, det, track)}"]
    if (n := limit(config, det, track)) is not None:
        command += ["--set", f"run.limit={n}"]
    for o in overrides:
        command += ["--set", o]

    def raise_open_files():  # AutoGluon (Chronos) leaks file handles
        soft, hard = resource.getrlimit(resource.RLIMIT_NOFILE)
        resource.setrlimit(resource.RLIMIT_NOFILE, (min(open_files, hard), hard))

    failure = None
    for attempt in range(retries + 1):
        print(f"=== {det} on {track}/{split} ({region})" + (f", attempt {attempt + 1}" if attempt else "")
              + f"  {time.strftime('%H:%M:%S')}", flush=True)
        proc = subprocess.Popen(command, cwd=ROOT, env={**os.environ, **variables}, stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
                                text=True, preexec_fn=raise_open_files if open_files else None)
        progress, failure = config["runner"]["progress_every"], None
        for line in proc.stdout:
            line = line.rstrip()
            failed_line = "FAILED" in line or "series failed" in line or "Error" in line
            count = line[1:].split("/")[0] if line.startswith("[") and "/" in line.split("]")[0] else ""
            done = count.isdigit()  # a progress line of tsad.cli: "[i/n] series: outcome"
            if failed_line or (done and int(count) % progress == 0):
                print("  " + line[:200], flush=True)
            if "series failed" in line or (failed_line and not done):
                failure = line[:200]
        if proc.wait() == 0:
            return None
        failure = failure or f"exit status {proc.returncode}"
    return failure


def run_analysis(command, overrides):
    args = shlex.split(command)
    full = [sys.executable, "-W", "ignore", "-m", f"tsad.analysis.{args[0]}", *args[1:]]
    for o in overrides:
        full += ["--set", o]
    proc = subprocess.run(full, cwd=ROOT, stdout=subprocess.DEVNULL, stderr=subprocess.PIPE, text=True)
    if proc.returncode != 0:
        return proc.stderr.strip().splitlines()[-1] if proc.stderr.strip() else f"exit status {proc.returncode}"
    return None


# --- commands -------------------------------------------------------------------------------------------------

def show(config, names, only, check):
    """Cached series per cell. Returns the number of cells with something missing."""
    incomplete = 0
    for name in names:
        print(f"{name}: {config['experiments'][name].get('note', '')}")
        for cell in cells(config, name, only):
            m = missing(config, cell)
            if m is None:
                status, incomplete = "checkpoint not trained (python scripts/run.py train)", incomplete + 1
            else:
                status = f"{m[1] - len(m[0])}/{m[1]} cached" + (f", missing e.g. {m[0][0]}" if m[0] and check else "")
                incomplete += bool(m[0])
            print(f"  {cell[0]:<18} {cell[1]}/{cell[2]} ({cell[3]}): {status}")
    return incomplete


def recipe_config(name, overrides):
    """The resolved prior, corpus, model and train blocks a recipe trains with (as tsad.train records them)."""
    sets = [f"train.name={name}", *(f"{k}={v}" for k, v in cli.load_config()["recipes"][name].items()), *overrides]
    config = cli.load_config(overrides=sets)
    return json.loads(json.dumps({k: config[k] for k in ("prior", "corpus", "model", "train")}))


def check_recipes(config, names, overrides):
    """Recipes whose resolved configuration differs from the finished run's run_config.json."""
    differ = []
    for name in names or list(config["recipes"]):
        path = cache.CACHE / "train" / name / "run_config.json"
        if not path.exists():
            print(f"=== {name}: not trained")
            continue
        stored, ours = json.loads(path.read_text()), recipe_config(name, overrides)
        diff = sorted(f"{b}.{k}" for b in stored for k in stored[b] if stored[b][k] != ours[b].get(k))
        # keys added to the config after the run, at their defaults (each new option defaults to off)
        added = sorted(f"{b}.{k}" for b in ours for k in ours[b] if k not in stored.get(b, {}))
        print(f"=== {name}: " + (f"differs in {diff}" if diff else "matches run_config.json")
              + (f" (options added since, at their defaults: {', '.join(added)})" if added else ""))
        if diff:
            differ.append(name)
    return differ


def train(config, names, overrides):
    failed = []
    for name in names or list(config["recipes"]):
        if (cache.CACHE / "train" / name / "ckpt.pt").exists():
            print(f"=== {name}: trained")
            continue
        command = [sys.executable, "-W", "ignore", "-m", "tsad.train", "--set", f"train.name={name}"]
        for key, value in config["recipes"][name].items():
            command += ["--set", f"{key}={value}"]
        for o in overrides:
            command += ["--set", o]
        print(f"=== {name}  {time.strftime('%H:%M:%S')}\n  " + " ".join(command[3:]), flush=True)
        if subprocess.run(command, cwd=ROOT).returncode != 0:
            failed.append(name)
    return failed


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("experiments", nargs="*", help="experiment names, `all`, or `train` followed by run names")
    parser.add_argument("--list", action="store_true", help="show every experiment and how much of it is cached")
    parser.add_argument("--check", action="store_true", help="cache only: report missing series and run nothing")
    parser.add_argument("--only", help="comma-separated detector ids: run only these")
    parser.add_argument("--retries", type=int, default=0, help="run a cell again while series fail (e.g. Chronos)")
    parser.add_argument("--no-analyses", action="store_true", help="score only")
    parser.add_argument("--set", dest="overrides", action="append", default=[])
    args = parser.parse_args()
    config = cli.load_config(overrides=args.overrides)
    if args.experiments[:1] == ["train"]:
        if args.check:
            differ = check_recipes(config, args.experiments[1:], args.overrides)
            print(f"\n{len(differ)} recipes differ from their run: {differ}" if differ else "\nevery trained recipe matches its run")
            sys.exit(1 if differ else 0)
        failed = train(config, args.experiments[1:], args.overrides)
        print(f"\n{len(failed)} training runs failed: {failed}" if failed else "\nall training runs done")
        sys.exit(1 if failed else 0)
    names = list(config["experiments"]) if args.list or args.experiments == ["all"] else args.experiments
    unknown = [n for n in names if n not in config["experiments"]]
    if unknown or not names:
        parser.error(f"unknown experiments {unknown}; known: {list(config['experiments'])}")
    only = set(args.only.split(",")) if args.only else None
    if args.list or args.check:
        incomplete = show(config, names, only, args.check)
        print(f"\n{incomplete} cells incomplete")
        sys.exit(1 if args.check and incomplete else 0)
    failed, analyses = [], []
    for name in names:
        for cell in cells(config, name, only):
            m = missing(config, cell)
            if m is None:
                failed.append((cell, "checkpoint not trained (python scripts/run.py train)"))
                print(f"=== {cell[0]}: checkpoint not trained; skipped", flush=True)
            elif m[0] and (failure := run_cell(config, cell, args.overrides, args.retries)):
                failed.append((cell, failure))
        analyses += [a for a in config["experiments"][name].get("analyses", []) if a not in analyses]
    if not args.no_analyses:
        for command in analyses:
            print(f"=== analysis {command}", flush=True)
            if failure := run_analysis(command, args.overrides):
                failed.append((("analysis", command), failure))
    for what, failure in failed:
        print(f"FAILED {' '.join(what)}: {failure}", file=sys.stderr)
    print(f"\n{len(failed)} failures" if failed else "\ndone")
    sys.exit(1 if failed else 0)


if __name__ == "__main__":
    main()
