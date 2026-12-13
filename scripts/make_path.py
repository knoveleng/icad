"""Held-out tracks PA and PB: the PATH powertrain sequences in TSB-AD's file layout.

  .venv/bin/python scripts/make_path.py

PATH (Correia et al., Big Data Research 2025; doi:10.5281/zenodo.13255120, MIT licence; normal.parquet and
anomalous.parquet of its Hugging Face mirror lcs-crr/PATH are kept in data/sources/PATH/) is in none of TSB-AD, mTSBench,
TAB, HAI and TEP. Every sequence is one simulated drive of an electric powertrain (16 channels, 10 Hz); its file name
holds the drive cycle, the initial conditions, the anomaly type and the step at which the anomaly starts (it lasts to
the end of the sequence). Taken as test sequences: the anomalous sequences whose anomaly starts after the first step, so
that every test holds normal points (those anomalous from the first step cannot be scored point-wise on their own).
Sequences are averaged over blocks of `resources.path.block` steps (2 Hz, the rate of the dataset's own experiments); a
block is anomalous if any of its steps is.

A series is a prefix of nominal sequences, one after another, then one test sequence. The nominal sequences are put in
an order fixed by `resources.path.seed` and taken whole until the prefix holds `resources.path.prefix_points` points.
  PA: nominal sequences of the test's own drive cycle (other initial conditions), as the dataset's training folds hold.
  PB: nominal sequences of any drive cycle, the same prefix for every test.
The tracks were fixed (this script, the entries and the baselines of `study.path`) before anything was run on them.
Writes data/sources/PATH-TSB/ and data/lists/PATH-same.csv, data/lists/PATH-mixed.csv.
"""
import sys
from pathlib import Path

import numpy as np
import pandas as pd
import pyarrow.parquet as pq

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from tsad import cli  # noqa: E402

SRC, OUT = ROOT / "data/sources/PATH", ROOT / "data/sources/PATH-TSB"
parts = lambda file_name: file_name.split(".")[0].split("_")   # cycle, temperature, charge, kind, start


def blocks(values, k):
    n = len(values) // k * k
    return values[:n].reshape(n // k, k, *values.shape[1:])


def sequences(path, wanted):
    """{file_name: (steps, 16) array} for the wanted file names, read one row group at a time."""
    found, file = {}, pq.ParquetFile(path)
    for g in range(file.metadata.num_row_groups):
        names = file.read_row_group(g, columns=["file_name"]).column("file_name").to_pylist()
        rows = [i for i, n in enumerate(names) if n in wanted]
        if rows:
            values = file.read_row_group(g, columns=["values"]).column("values").take(rows)
            for i, v in zip(rows, values):
                found[names[i]] = np.asarray(v.values.flatten().to_numpy(zero_copy_only=False), dtype=float).reshape(-1, 16)
    return found


def main():
    spec = cli.load_config()["resources"]["path"]
    k, want = spec["block"], spec["prefix_points"]
    OUT.mkdir(parents=True, exist_ok=True)
    nominal = pq.read_table(SRC / "normal.parquet", columns=["file_name", "n_steps"]).to_pandas().sort_values("file_name")
    tests = pq.read_table(SRC / "anomalous.parquet", columns=["file_name"]).to_pandas()["file_name"]
    tests = sorted(n for n in tests if int(parts(n)[4]) > 0)
    rng = np.random.default_rng(spec["seed"])

    def chosen(frame):  # whole sequences in a fixed random order until the prefix is long enough
        order, total, names = rng.permutation(len(frame)), 0, []
        for j in order:
            names.append(frame["file_name"].iloc[j])
            total += frame["n_steps"].iloc[j] // k
            if total >= want:
                break
        return names

    mixed = chosen(nominal)
    cycle_of = nominal["file_name"].map(lambda n: parts(n)[0])
    same = {c: chosen(nominal[cycle_of == c]) for c in sorted({parts(n)[0] for n in tests})}
    needed = set(mixed) | {n for names in same.values() for n in names}
    normal = {n: blocks(v, k).mean(axis=1) for n, v in sequences(SRC / "normal.parquet", needed).items()}
    anomalous = sequences(SRC / "anomalous.parquet", set(tests))
    lists = {"same": [], "mixed": []}
    for i, test in enumerate(tests, 1):
        cycle, _, _, kind, start = parts(test)
        after = blocks(anomalous[test], k).mean(axis=1)
        flag = blocks((np.arange(len(anomalous[test])) >= int(start)).astype(int), k).max(axis=1)
        for which, names in (("same", same[cycle]), ("mixed", mixed)):
            before = np.concatenate([normal[n] for n in names])
            values = np.concatenate([before, after])
            labels = np.concatenate([np.zeros(len(before), dtype=int), flag])
            if np.isnan(values).any() or not flag.any() or flag.all():
                raise ValueError(f"{test}: missing values, or a test without normal or without anomalous points")
            out = pd.DataFrame(values, columns=[f"c{j}" for j in range(values.shape[1])])
            out["Label"] = labels
            name = f"{i:03d}{which[0]}_PATH_id_{i}_{cycle}-{kind}_tr_{len(before)}_1st_{len(before) + int(flag.argmax())}.csv"
            out.to_csv(OUT / name, index=False)
            lists[which].append({"file_name": name, "source": test, "cycle": cycle, "kind": kind, "prefix_sequences": len(names),
                                 "test_points": len(after), "anomalous": float(flag.mean())})
    for which, rows in lists.items():
        pd.DataFrame(rows).to_csv(ROOT / f"data/lists/PATH-{which}.csv", index=False)
        frame = pd.DataFrame(rows)
        print(f"{which}: {len(rows)} series, prefix sequences {frame['prefix_sequences'].min()}-{frame['prefix_sequences'].max()}, "
              f"test points {frame['test_points'].min()}-{frame['test_points'].max()}")


if __name__ == "__main__":
    main()
