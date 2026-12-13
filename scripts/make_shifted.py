"""Development tracks SU and SM: TSB-AD tuning series with the data after the prefix moved to another operating point.

  .venv/bin/python scripts/make_shifted.py

For every tuning series whose prefix holds at least `resources.shifted.min_prefix` points and every condition in
`resources.shifted.conditions`, the values after the prefix of a subset of channels (all of a univariate series,
`channel_fraction` of a multivariate one, among channels that vary inside the prefix) become
(x - m) * gain + m + sign * offset * s, with m and s the channel's mean and standard deviation on the prefix and a
random sign per channel. Labels are unchanged: the move is a new normal state, not an anomaly. The condition's key is
appended to the first field of the file name. Writes data/sources/TSB-AD-shifted/, data/lists/shifted-{U,M}.csv and
the same lists restricted to the conditions in `resources.shifted.short` (split dev_short, for costly entries).
"""
import sys
from pathlib import Path

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from tsad import cli, data  # noqa: E402


def main():
    config = cli.load_config()
    spec, tracks = config["resources"]["shifted"], config["resources"]["tracks"]
    for source, target in spec["tracks"].items():
        out = ROOT / tracks[target]["data_dir"]
        out.mkdir(parents=True, exist_ok=True)
        rows = []
        for i, name in enumerate(data.series_names(config, source, "tuning", None)):
            series = data.load(config, source, name)
            if not spec["min_prefix"] <= series.train_len < len(series.data):
                continue
            frame = pd.read_csv(data.series_path(config, source, name)).dropna()
            prefix = series.data[:series.train_len]
            varying = np.flatnonzero(prefix.std(axis=0) > 0)
            rng = np.random.default_rng([spec["seed"], i])
            n_moved = len(varying) if series.data.shape[1] == 1 else max(1, round(spec["channel_fraction"] * len(varying)))
            moved = np.sort(rng.choice(varying, size=n_moved, replace=False))
            sign = rng.choice([-1.0, 1.0], size=n_moved)
            m, s = prefix[:, moved].mean(axis=0), prefix[:, moved].std(axis=0)
            head, rest = name.split("_", 1)
            for key, c in spec["conditions"].items():
                values = series.data.copy()
                values[series.train_len:, moved] = (values[series.train_len:, moved] - m) * c["gain"] + m + sign * c["offset"] * s
                new = pd.DataFrame(values, columns=frame.columns[:-1])
                new[frame.columns[-1]] = series.label
                new_name = f"{head}{key}_{rest}"
                new.to_csv(out / new_name, index=False)
                rows.append({"file_name": new_name, "source": name, "condition": key, "channels": series.data.shape[1],
                             "moved": len(moved)})
        rows = pd.DataFrame(rows)
        rows.to_csv(ROOT / tracks[target]["file_lists"]["dev"], index=False)
        rows[rows["condition"].isin(spec["short"])].to_csv(ROOT / tracks[target]["file_lists"]["dev_short"], index=False)
        print(f"{target}: {len(rows)} series from {len(rows) // len(spec['conditions'])} tuning series of track {source}")


if __name__ == "__main__":
    main()
