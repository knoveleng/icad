"""Offline regression check: rerun every cache-only analysis and compare its `results` with the stored JSON.

  python scripts/maintenance/check_analyses.py            # compare, then restore the stored files
  python scripts/maintenance/check_analyses.py --keep     # keep the regenerated files

Each stored results/analysis/<name>.json records the command that wrote it (meta.command). The command is run
again; the regenerated `results` section must equal the stored one exactly (meta holds the date and the commit
and is not compared). Analyses that run the model (`study.check.skip`) are left out. Nothing here scores a
series: an analysis reads the metric cache only, so a missing cache entry shows as a difference, not as a run.
"""
import argparse
import json
import shlex
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "results" / "analysis"


def differences(a, b, path="results"):
    """Paths at which two JSON values differ (first 5 per file are printed)."""
    if type(a) is not type(b):
        return [path]
    if isinstance(a, dict):
        return [p for k in sorted(set(a) | set(b)) for p in (differences(a[k], b[k], f"{path}.{k}") if k in a and k in b else [f"{path}.{k}"])]
    if isinstance(a, list):
        return [f"{path}[len]"] if len(a) != len(b) else [p for i, (x, y) in enumerate(zip(a, b)) for p in differences(x, y, f"{path}[{i}]")]
    return [] if a == b or (a != a and b != b) else [path]


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--keep", action="store_true", help="keep the regenerated outputs instead of restoring the stored ones")
    args = parser.parse_args()
    skip = set(yaml.safe_load((ROOT / "config/default.yaml").read_text())["study"]["check"]["skip"])
    backup = Path(tempfile.mkdtemp(prefix="analysis_before_"))
    shutil.copytree(OUT, backup / "analysis")
    same, changed, failed = [], [], []
    for stored in sorted((backup / "analysis").glob("*.json")):
        name = stored.stem
        before = json.loads(stored.read_text())
        if before["meta"]["analysis"] in skip or name in skip:
            continue
        command = shlex.split(before["meta"]["command"])
        run = subprocess.run([sys.executable, "-W", "ignore", *command[1:]], cwd=ROOT, capture_output=True, text=True)
        if run.returncode != 0:
            failed.append(name)
            print(f"FAILED    {name}: {run.stderr.strip().splitlines()[-1] if run.stderr.strip() else 'no message'}")
            continue
        diff = differences(before["results"], json.loads((OUT / f"{name}.json").read_text())["results"])
        (changed if diff else same).append(name)
        sections = sorted({d.split(".")[1].split("[")[0] for d in diff if "." in d})
        print(f"{'DIFFERENT' if diff else 'identical'} {name}" + (f": {len(diff)} values in sections {sections}, e.g. {diff[:3]}" if diff else ""))
    if not args.keep:
        shutil.rmtree(OUT)
        shutil.copytree(backup / "analysis", OUT)
    print(f"\n{len(same)} identical, {len(changed)} different, {len(failed)} failed; skipped {sorted(skip)}; stored copy in {backup}")
    sys.exit(1 if changed or failed else 0)


if __name__ == "__main__":
    main()
