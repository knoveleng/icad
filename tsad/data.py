"""TSB-AD series loading, following TSB-AD's benchmark scripts (benchmark_exp/Run_Detector_*.py)."""
from dataclasses import dataclass
from pathlib import Path

import numpy as np
import pandas as pd

from . import cache

ROOT = cache.ROOT


@dataclass
class Series:
    name: str          # file name, e.g. 003_NAB_id_3_WebService_tr_1362_1st_1462.csv
    digest: str        # hash of the file content: how the series enters cache keys
    data: np.ndarray   # (T, C) float
    label: np.ndarray  # (T,) int, 1 = anomalous
    train_len: int     # anomaly-free prefix length encoded in the file name (_tr_<n>_)


def series_names(config: dict, track: str, split: str, limit=None) -> list[str]:
    path = ROOT / config["resources"]["tracks"][track]["file_lists"][split]
    names = pd.read_csv(path)["file_name"].tolist()
    return names[:limit] if limit else names


def series_path(config: dict, track: str, name: str) -> Path:
    return ROOT / config["resources"]["tracks"][track]["data_dir"] / name


def load(config: dict, track: str, name: str, region: str = "full") -> Series:
    path = series_path(config, track, name)
    df = pd.read_csv(path).dropna()
    data = df.iloc[:, 0:-1].values.astype(float)
    label = df["Label"].astype(int).to_numpy()
    train_len = int(name.split(".")[0].split("_")[-3])
    if region == "test":
        data, label, train_len = data[train_len:], label[train_len:], 0
    elif region not in ("full", "holdout"):  # holdout: the detector sees everything; the evaluate stage drops the prefix
        raise ValueError(f"run.region must be full, test or holdout, got {region!r}")
    return Series(name, cache.content_digest(path), data, label, train_len)
