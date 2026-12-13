"""Write the TAB series that neither TSB-AD nor mTSBench contains in TSB-AD's file layout: the held-out tracks TU and TM.

  .venv/bin/python scripts/make_tab.py

TAB (github.com/decisionintelligence/TAB; TAB_dataset.zip from its Google Drive link, kept in data/sources/TAB/) stores a
series as rows (date, data, cols): one block of rows per column, the last block being the label. Taken here: GAIA
(univariate, track TU) and SKAB, ASD, PUMP (multivariate, track TM); every other TAB dataset is, or is derived from, data
already used. The prefix length in the file name (`_tr_<n>_`) is TAB's train length from DETECT_META.csv; labels inside the
prefix are kept as they are (some GAIA prefixes contain labelled anomalies), and `clean_prefix` in the list says which.
Writes data/sources/TAB-TSB/ and data/lists/TAB-U.csv, data/lists/TAB-M.csv.
"""
import io
import zipfile
from pathlib import Path

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
SRC, OUT = ROOT / "data/sources/TAB/TAB_dataset.zip", ROOT / "data/sources/TAB-TSB"
INSIDE = "dataset/anomaly_detect/"
TAKE = {"GAIA": "U", "SKAB": "M", "ASD": "M", "PUMP": "M"}   # PUMP last: its 44 channels x 220k points are the memory-heavy ones


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    archive = zipfile.ZipFile(SRC)
    meta = pd.read_csv(io.BytesIO(archive.read(INSIDE + "DETECT_META.csv")))
    meta = meta[meta["dataset_name"].isin(TAKE)]
    meta = meta.assign(order=meta["dataset_name"].map(list(TAKE).index)).sort_values(["order", "file_name"])
    lists = {"U": [], "M": []}
    for i, row in enumerate(meta.itertuples(), 1):
        long = pd.read_csv(io.BytesIO(archive.read(INSIDE + "data/" + row.file_name)))
        n = int(long["cols"].value_counts().max())
        if len(long) % n or n != row.time_steps:
            raise ValueError(f"{row.file_name}: {len(long)} rows do not split into blocks of {row.time_steps}")
        blocks = long["data"].to_numpy(dtype=float).reshape(-1, n)
        values, label = blocks[:-1].T, blocks[-1]
        if np.isnan(blocks).any() or not np.isin(label, (0, 1)).all() or not label.any():
            raise ValueError(f"{row.file_name}: missing values, or labels that are not 0/1 with at least one anomaly")
        if (values.shape[1] == 1) != (TAKE[row.dataset_name] == "U") or not label[row.train_lens:].any():
            raise ValueError(f"{row.file_name}: unexpected channel count or no anomaly after the prefix")
        frame = pd.DataFrame(values, columns=[f"c{j}" for j in range(values.shape[1])])
        frame["Label"] = label.astype(int)
        tail = Path(row.file_name).stem.replace("_", "-").replace(".", "-")
        name = f"{i:03d}_{row.dataset_name}_id_{i}_{tail}_tr_{row.train_lens}_1st_{int(label.argmax())}.csv"
        frame.to_csv(OUT / name, index=False)
        lists[TAKE[row.dataset_name]].append({"file_name": name, "source": row.file_name, "channels": values.shape[1],
                                              "length": n, "clean_prefix": not label[:row.train_lens].any()})
    (ROOT / "data/lists").mkdir(exist_ok=True)
    for track, rows in lists.items():
        pd.DataFrame(rows).to_csv(ROOT / f"data/lists/TAB-{track}.csv", index=False)
        print(f"track T{track}: {len(rows)} series, {sum(r['clean_prefix'] for r in rows)} with a clean prefix")


if __name__ == "__main__":
    main()
