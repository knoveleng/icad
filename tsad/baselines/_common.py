"""Shared pieces of the one-line baselines."""
import numpy as np


def znorm_channels(data: np.ndarray) -> np.ndarray:
    """(T, C) -> each channel scaled to zero mean, unit variance over the series (constant channels -> 0)."""
    sd = data.std(axis=0)
    return (data - data.mean(axis=0)) / np.where(sd > 0, sd, 1.0)
