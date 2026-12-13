"""The same score at every point: the floor of a metric, and a check of its implementation against published floors."""
import numpy as np

from ..detector import Detector


class Constant(Detector):
    PARAM_SCHEMA = {}

    def score(self, data, train_len, params):
        return np.zeros(len(data))


DETECTOR = Constant
