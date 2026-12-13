"""Squared first difference: the second one-line baseline (see moving_variance.py)."""
import numpy as np

from ..detector import Detector
from ._common import znorm_channels


class SquaredDiff(Detector):
    PARAM_SCHEMA = {}

    def score(self, data, train_len, params):
        z = znorm_channels(data)
        d = np.diff(z, axis=0, prepend=z[:1])
        return (d**2).mean(axis=1)


DETECTOR = SquaredDiff
