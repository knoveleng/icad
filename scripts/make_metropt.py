"""Case-study track MP: the six reported failures of the MetroPT metro-train compressor data in TSB-AD's file layout.

  .venv/bin/python scripts/make_metropt.py

MetroPT-3 (Veloso et al.; UCI dataset 791, doi:10.24432/C5VW3R, CC BY 4.0) and MetroPT2 (doi:10.5281/zenodo.7766691,
CC BY 4.0), kept in data/sources/MetroPT/, are sensor records of the air production unit of metro trains in service in
Porto; the operator's failure reports (`resources.metropt.failures`, copied from the two dataset pages) give four air
leaks in MetroPT-3 and an air leak and an oil leak in MetroPT2. Neither is in TSB-AD, mTSBench, TAB, HAI, TEP or PATH.

  rate    MetroPT-3 as recorded (10 s); MetroPT2 averaged over blocks of `block_m2` records (1 s to 10 s), without
          its GPS columns
  test    from `before_hours` before the failure starts to its end; label 1 during the failure
  prefix  the `prefix_points` records before the test that lie in no reported failure
Six series are too few for a test of significance; the track is reported per failure. It was fixed (this script, the
entries and the baselines of `study.metropt`) before anything was run on it.
Writes data/sources/MetroPT-TSB/ and data/lists/MetroPT.csv.
"""
import sys
import zipfile
from pathlib import Path

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from tsad import cli  # noqa: E402

SRC, OUT = ROOT / "data/sources/MetroPT", ROOT / "data/sources/MetroPT-TSB"


def records(source, block):
    """(timestamps, DataFrame of signals) of one source at the common rate."""
    if source == "M3":
        with zipfile.ZipFile(SRC / "metropt3.zip") as archive:
            frame = pd.read_csv(archive.open("MetroPT3(AirCompressor).csv"), index_col=0)
    else:
        frame = pd.read_csv(SRC / "MetroPT2.csv")
        frame = frame[[c for c in frame.columns if not c.startswith("gps")]]
    stamps = pd.to_datetime(frame.pop("timestamp"))
    order = np.argsort(stamps.to_numpy(), kind="stable")
    stamps, frame = stamps.iloc[order].reset_index(drop=True), frame.iloc[order].reset_index(drop=True).astype(float)
    if source == "M2":
        n = len(frame) // block * block
        frame = frame.iloc[:n].groupby(np.arange(n) // block).mean()
        stamps = stamps.iloc[:n:block].reset_index(drop=True)   # a block carries the time of its first record
    return stamps, frame.ffill().bfill()


def main():
    spec = cli.load_config()["resources"]["metropt"]
    want, lead = spec["prefix_points"], pd.Timedelta(hours=spec["before_hours"])
    OUT.mkdir(parents=True, exist_ok=True)
    rows, i = [], 0
    for source in ("M3", "M2"):
        stamps, frame = records(source, spec["block_m2"])
        failures = [(pd.Timestamp(f["start"]), pd.Timestamp(f["end"]), f["kind"]) for f in spec["failures"][source]]
        in_failure = np.zeros(len(stamps), dtype=bool)
        for start, end, _ in failures:
            in_failure |= ((stamps >= start) & (stamps <= end)).to_numpy()
        for start, end, kind in failures:
            i += 1
            test = ((stamps >= start - lead) & (stamps <= end)).to_numpy()
            first = int(test.argmax())
            before = np.flatnonzero(~in_failure[:first])[-want:]
            if len(before) < want or in_failure[first:][: int((stamps < start).to_numpy()[first:].sum())].any():
                raise ValueError(f"{source} {start}: short prefix, or an earlier failure inside the test")
            index = np.concatenate([before, np.flatnonzero(test)])
            labels = np.concatenate([np.zeros(want, dtype=int), (stamps[test] >= start).astype(int)])
            out = pd.DataFrame(frame.to_numpy()[index], columns=[f"c{j}" for j in range(frame.shape[1])])
            out["Label"] = labels
            name = f"{i:03d}_MetroPT_id_{i}_{kind}{i}-{source}_tr_{want}_1st_{int(labels.argmax())}.csv"
            out.to_csv(OUT / name, index=False)
            rows.append({"file_name": name, "source": source, "kind": kind, "start": str(start), "end": str(end),
                         "channels": frame.shape[1], "test_points": int(test.sum()), "anomalous": float(labels[want:].mean())})
            print(rows[-1], flush=True)
    pd.DataFrame(rows).to_csv(ROOT / "data/lists/MetroPT.csv", index=False)


if __name__ == "__main__":
    main()
