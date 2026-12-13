"""Development track HM: the HAI industrial-control testbed recordings in TSB-AD's file layout.

  .venv/bin/python scripts/make_hai.py

HAI (github.com/icsdataset/hai, CC BY-SA 4.0; versions 20.07, 21.03, 22.04 and 23.05 kept in data/sources/HAI/) is in
none of TSB-AD, mTSBench and TAB. Each test recording of a version becomes one series: the end of that version's first
attack-free training recording (`resources.hai.prefix_blocks` points) as the prefix, then the test recording, both
averaged over blocks of `resources.hai.block` seconds (a block is anomalous if any of its seconds is). The track was
made for development after every benchmark here had been seen; nothing on it is a held-out result. Splits
chunks_<n> hold the same prefix followed by one stretch of n points of a test recording (consecutive stretches with at
least one anomalous point and at most `chunk_max_anomalous` of them anomalous): a long reference recording and a short
test recording made on another day. Writes data/sources/HAI-TSB/, data/lists/HAI.csv and data/lists/HAI-chunks-<n>.csv.
"""
import sys
from pathlib import Path

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from tsad import cli  # noqa: E402

SRC, OUT = ROOT / "data/sources/HAI", ROOT / "data/sources/HAI-TSB"
# version -> (prefix file, test files, separator, label column or None where labels are in separate files)
VERSIONS = {
    "2007": ("hai-20.07/train1.csv.gz", ["hai-20.07/test1.csv.gz", "hai-20.07/test2.csv.gz"], ";", "attack"),
    "2103": ("hai-21.03/train1.csv.gz", [f"hai-21.03/test{i}.csv.gz" for i in range(1, 6)], ",", "attack"),
    "2204": ("hai-22.04/train1.csv", [f"hai-22.04/test{i}.csv" for i in range(1, 5)], ",", "Attack"),
    "2305": ("hai-23.05/hai-train1.csv", ["hai-23.05/hai-test1.csv", "hai-23.05/hai-test2.csv"], ",", None),
}
NOT_DATA = ("time", "timestamp", "attack", "Attack", "attack_P1", "attack_P2", "attack_P3")


def blocks(values, k):
    n = len(values) // k * k
    return values[:n].reshape(n // k, k, *values.shape[1:])


def main():
    spec = cli.load_config()["resources"]["hai"]
    k, prefix = spec["block"], spec["prefix_blocks"]
    OUT.mkdir(parents=True, exist_ok=True)
    rows, i, chunks = [], 0, {size: [] for size in spec["chunks"]}
    for version, (train, tests, sep, label_col) in VERSIONS.items():
        head = pd.read_csv(SRC / train, sep=sep)
        channels = [c for c in head.columns if c not in NOT_DATA]
        if label_col and head[label_col].any():
            raise ValueError(f"{train}: the training recording has labelled attacks")
        before = blocks(head[channels].to_numpy(dtype=float), k).mean(axis=1)[-prefix:]
        for test in tests:
            i += 1
            frame = pd.read_csv(SRC / test, sep=sep)
            if label_col:
                label = frame[label_col].to_numpy()
            else:
                label = pd.read_csv(SRC / test.replace("hai-test", "label-test"))["label"].to_numpy()
            if len(label) != len(frame) or not np.isin(label, (0, 1)).all():
                raise ValueError(f"{test}: labels do not match the recording")
            values = np.concatenate([before, blocks(frame[channels].to_numpy(dtype=float), k).mean(axis=1)])
            labels = np.concatenate([np.zeros(len(before), dtype=int), blocks(label, k).max(axis=1).astype(int)])
            if np.isnan(values).any() or not labels.any():
                raise ValueError(f"{test}: missing values or no anomaly")
            out = pd.DataFrame(values, columns=channels)
            out["Label"] = labels
            name = f"{i:03d}_HAI_id_{i}_{version}-{Path(test).name.split('.')[0]}_tr_{len(before)}_1st_{int(labels.argmax())}.csv"
            out.to_csv(OUT / name, index=False)
            rows.append({"file_name": name, "source": test, "channels": len(channels), "length": len(out),
                         "anomalous": float(labels[len(before):].mean())})
            n0 = len(before)
            for size in spec["chunks"]:  # the same prefix, then one stretch of the test recording
                usable = [j for j in range((len(out) - n0) // size)
                          if 0 < labels[n0 + j * size:n0 + (j + 1) * size].mean() <= spec["chunk_max_anomalous"]]
                keep = sorted({usable[round(x)] for x in np.linspace(0, len(usable) - 1, min(len(usable), spec["chunks_per_recording"]))})
                for j in keep:  # evenly spread over the usable stretches
                    part = labels[n0 + j * size:n0 + (j + 1) * size]
                    piece = pd.concat([out.iloc[:n0], out.iloc[n0 + j * size:n0 + (j + 1) * size]])
                    chunk_name = (f"{i:03d}c{size}-{j}_HAI_id_{i}_{version}-{Path(test).name.split('.')[0]}"
                                  f"_tr_{n0}_1st_{n0 + int(part.argmax())}.csv")
                    piece.to_csv(OUT / chunk_name, index=False)
                    chunks[size].append({"file_name": chunk_name, "source": name, "start": n0 + j * size,
                                         "anomalous": float(part.mean())})
    pd.DataFrame(rows).to_csv(ROOT / "data/lists/HAI.csv", index=False)
    for size, found in chunks.items():
        pd.DataFrame(found).to_csv(ROOT / f"data/lists/HAI-chunks-{size}.csv", index=False)
        print(f"chunks of {size}: {len(found)} series")


if __name__ == "__main__":
    main()
