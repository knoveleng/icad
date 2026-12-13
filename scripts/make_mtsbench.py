"""Write mTSBench (hf.co/datasets/PLAN-Lab/mTSBench, unpacked in data/sources/mTSBench) in TSB-AD's file layout.

  .venv/bin/python scripts/make_mtsbench.py

One file per series of the published result matrix (344 series): the rows of <series>_train.csv followed by the rows of
<series>_test.csv, feature columns then `Label`. The train rows carry label 0 (mTSBench's train splits are
anomaly-free) and their count is the `_tr_<n>_` field of the file name, which the loader reads as the prefix length.
Metrics for this track are computed on the test rows only (run.region=holdout). Features are selected by name:
some train files have no `is_anomaly` column. Writes data/sources/mTSBench-TSB/ and data/lists/mTSBench.csv.
"""
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
SRC, OUT = ROOT / "data/sources/mTSBench", ROOT / "data/sources/mTSBench-TSB"
MATRIX = ROOT / "data/sources/mTSBench-published/performance_matrix_vus_pr.csv"


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    tests = {p.name[:-len("_test.csv")]: p for p in SRC.glob("*/*_test.csv")}
    names = []
    for i, series in enumerate(pd.read_csv(MATRIX)["Dataset"], 1):
        test = pd.read_csv(tests[series])
        train = pd.read_csv(tests[series].with_name(f"{series}_train.csv"))
        features = [c for c in test.columns if c not in ("timestamp", "is_anomaly")]
        if [c for c in train.columns if c not in ("timestamp", "is_anomaly")] != features:
            raise ValueError(f"{series}: train and test features differ")
        if "is_anomaly" in train.columns and train["is_anomaly"].any():
            raise ValueError(f"{series}: labelled anomalies in the train split")
        both = pd.concat([train[features], test[features]], ignore_index=True)
        if both.isna().any().any():
            raise ValueError(f"{series}: missing values")
        label = [0] * len(train) + test["is_anomaly"].astype(int).tolist()
        both["Label"] = label
        first = label.index(1)
        dataset = tests[series].parent.name.replace("_", "-")
        tail = series.split("_", 1)[1] if "_" in series else series
        name = f"{i:03d}_{dataset}_id_{i}_{tail.replace('.', '-')}_tr_{len(train)}_1st_{first}.csv"
        both.to_csv(OUT / name, index=False)
        names.append({"file_name": name, "series": series})
    (ROOT / "data/lists").mkdir(exist_ok=True)
    pd.DataFrame(names).to_csv(ROOT / "data/lists/mTSBench.csv", index=False)
    print(f"wrote {len(names)} series to {OUT}")


if __name__ == "__main__":
    main()
