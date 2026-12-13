"""Held-out track CW: the CARE to Compare wind-turbine anomaly events in TSB-AD's file layout.

  .venv/bin/python scripts/make_care.py

CARE to Compare (Gück, Roelofs and Faulstich, Data 2024; doi:10.5281/zenodo.15846963, version 6, CC BY-SA 4.0; the zip
is kept in data/sources/CARE/) is in none of TSB-AD, mTSBench, TAB, HAI, TEP and PATH. Each of its datasets is one real
turbine: a training year and a prediction frame of 10-minute SCADA records; 45 prediction frames hold a labelled anomaly
event that ends where the fault starts. Taken as test series: those 45.

  channels  every sensor column but the min, max and std aggregates (the authors recommend the averages only)
  normal    the training rows whose status is in `resources.care.normal_status` (normal operation and idling), as
            CARE prescribes for training
  test      the last `lead_points` normal rows of the training year, then the prediction frame up to the end of the
            event, as it is (the status column of farm A is not usable inside prediction frames); the rows after the
            event follow the fault and carry no label, so they are left out
  prefix    the `prefix_points` normal rows before the test
  label     1 inside the event window
Missing values are filled from the previous record (the first ones from the next); a channel with no value is zero.
The track was fixed (this script, the entries and the baselines of `study.care`) before anything was run on it.
Writes data/sources/CARE-TSB/ and data/lists/CARE.csv.
"""
import sys
import zipfile
from pathlib import Path

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from tsad import cli  # noqa: E402

SRC, OUT = ROOT / "data/sources/CARE/CARE_To_Compare.zip", ROOT / "data/sources/CARE-TSB"
META = ("time_stamp", "asset_id", "id", "train_test", "status_type_id")
DROPPED = ("_min", "_max", "_std")


def main():
    spec = cli.load_config()["resources"]["care"]
    lead, want = spec["lead_points"], spec["prefix_points"]
    OUT.mkdir(parents=True, exist_ok=True)
    archive, rows, i = zipfile.ZipFile(SRC), [], 0
    for farm in "ABC":
        base = f"CARE_To_Compare/Wind Farm {farm}/"
        events = pd.read_csv(archive.open(base + "event_info.csv"), sep=";")
        for _, event in events[events["event_label"] == "anomaly"].sort_values("event_id").iterrows():
            i += 1
            frame = pd.read_csv(archive.open(f"{base}datasets/{event['event_id']}.csv"), sep=";",
                                usecols=lambda c: not c.endswith(DROPPED))
            sensors = [c for c in frame.columns if c not in META]
            train = frame[frame["train_test"] == "train"]
            normal = train[train["status_type_id"].isin(spec["normal_status"])]
            after = frame[(frame["train_test"] == "prediction") & (frame["id"] <= event["event_end_id"])]
            if len(normal) < lead + want:
                raise ValueError(f"{farm}/{event['event_id']}: {len(normal)} normal training rows")
            series = pd.concat([normal.iloc[-(lead + want):], after])
            values = series[sensors].astype(float).ffill().bfill().fillna(0.0).to_numpy()
            labels = np.concatenate([np.zeros(lead + want, dtype=int), (after["id"] >= event["event_start_id"]).astype(int)])
            if not labels.any():
                raise ValueError(f"{farm}/{event['event_id']}: no event row in the prediction frame")
            out = pd.DataFrame(values, columns=[f"c{j}" for j in range(values.shape[1])])
            out["Label"] = labels
            name = f"{i:03d}_CARE_id_{i}_ev{event['event_id']}-{farm}_tr_{want}_1st_{int(labels.argmax())}.csv"
            out.to_csv(OUT / name, index=False)
            rows.append({"file_name": name, "farm": farm, "event": int(event["event_id"]), "channels": len(sensors),
                         "test_points": len(series) - want, "anomalous": float(labels[want:].mean()),
                         "description": str(event["event_description"])[:60]})
            print(name, len(sensors), len(series) - want, round(rows[-1]["anomalous"], 3), flush=True)
    frame = pd.DataFrame(rows)
    frame.to_csv(ROOT / "data/lists/CARE.csv", index=False)
    print(frame.groupby("farm")[["channels", "test_points", "anomalous"]].agg(["count", "min", "median", "max"]).round(3).to_string())


if __name__ == "__main__":
    main()
