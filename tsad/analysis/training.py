"""What each training run in `study.training.runs` cost and how it validates on the prior.

  python -m tsad.analysis.training

Reads cache/train/<run>/final.json (written by tsad.train) and nothing else: parameters, steps, samples, GPU-hours,
peak GPU memory, and the point-level average precision on held-out prior samples with the true reference (`ap`) and
with an unrelated reference of the same mean and spread (`ap_shuffled_ref`). Writes results/analysis/training.{json,md}.
"""
import argparse
import json

from .. import cache, cli
from . import _output

KEEP = ("n_params", "steps", "samples", "gpu_hours", "peak_gpu_mb", "device", "ap", "ap_shuffled_ref")


def compute(config) -> dict:
    runs = {}
    for label, run in config["study"]["training"]["runs"].items():
        final = json.loads((cache.CACHE / "train" / run / "final.json").read_text())
        runs[label] = {"run": run, **{k: final[k] for k in KEEP}}
    return {"unit": "ap: average precision (fraction); gpu_hours: hours on one GPU", "runs": runs}


def render(r):
    print("# Training runs\n")
    print("| Model | Run | Parameters | Steps | Samples | GPU-hours | Peak GPU MB | AP, true reference | AP, unrelated reference |")
    print("|---|---|---|---|---|---|---|---|---|")
    for label, x in r["runs"].items():
        print(f"| {label} | {x['run']} | {x['n_params']:,} | {x['steps']:,} | {x['samples']:,} | {x['gpu_hours']:.2f} | "
              f"{x['peak_gpu_mb']:.0f} | {x['ap']:.3f} | {x['ap_shuffled_ref']:.3f} |")


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--set", dest="overrides", action="append", default=[])
    config = cli.load_config(overrides=parser.parse_args().overrides)
    _output.save("training", compute(config), render, fenced=False)


if __name__ == "__main__":
    main()
