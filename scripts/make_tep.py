"""Development track TE: Tennessee Eastman process simulations in TSB-AD's file layout.

  .venv/bin/python scripts/make_tep.py

"Additional Tennessee Eastman Process Simulation Data for Anomaly Detection Evaluation" (Rieth et al., Harvard
Dataverse, doi:10.7910/DVN/6C3JR1; the RData files are kept in data/sources/TEP/) is in none of TSB-AD, mTSBench, TAB and
HAI. Every simulation run is a separate recording of 52 channels. A series here is `resources.tep.prefix_runs` fault-free
test runs one after another (the prefix: 960 points each, so the prefix itself has a join every 960 points), then one
faulty test run of 960 points whose fault starts at point 161 and lasts to the end. Taken: the first
`resources.tep.runs_per_fault` runs of each of the 20 faults. The track is a second source with a separately recorded
prefix and a short test, made for development after every benchmark here had been seen; nothing on it is a held-out
result. Writes data/sources/TEP-TSB/ and data/lists/TEP.csv.
"""
import sys
from pathlib import Path

import numpy as np
import pandas as pd
import pyreadr

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from tsad import cli  # noqa: E402

SRC, OUT = ROOT / "data/sources/TEP", ROOT / "data/sources/TEP-TSB"
FAULT_START = 160   # points of a faulty test run before the fault (8 hours at 3 minutes per point)


def main():
    spec = cli.load_config()["resources"]["tep"]
    OUT.mkdir(parents=True, exist_ok=True)
    free = pyreadr.read_r(SRC / "TEP_FaultFree_Testing.RData")["fault_free_testing"]
    channels = [c for c in free.columns if c.startswith(("xmeas", "xmv"))]
    free = free[free["simulationRun"] <= spec["prefix_runs"]].sort_values(["simulationRun", "sample"])
    before = free[channels].to_numpy(dtype=float)
    faulty = pyreadr.read_r(SRC / "TEP_Faulty_Testing.RData")["faulty_testing"]
    faulty = faulty[faulty["simulationRun"] <= spec["runs_per_fault"]]
    rows, i = [], 0
    for (fault, run), frame in faulty.groupby(["faultNumber", "simulationRun"], sort=True):
        i += 1
        after = frame.sort_values("sample")[channels].to_numpy(dtype=float)
        labels = np.concatenate([np.zeros(len(before) + FAULT_START, dtype=int), np.ones(len(after) - FAULT_START, dtype=int)])
        values = np.concatenate([before, after])
        if np.isnan(values).any() or len(after) != 960:
            raise ValueError(f"fault {fault} run {run}: missing values or not 960 points")
        out = pd.DataFrame(values, columns=channels)
        out["Label"] = labels
        name = f"{i:03d}_TEP_id_{i}_f{int(fault):02d}-r{int(run)}_tr_{len(before)}_1st_{len(before) + FAULT_START}.csv"
        out.to_csv(OUT / name, index=False)
        rows.append({"file_name": name, "fault": int(fault), "run": int(run), "channels": len(channels), "length": len(out),
                     "anomalous": float(labels[len(before):].mean())})
    pd.DataFrame(rows).to_csv(ROOT / "data/lists/TEP.csv", index=False)
    print(f"{len(rows)} series, prefix {len(before)} points, {len(channels)} channels")


if __name__ == "__main__":
    main()
