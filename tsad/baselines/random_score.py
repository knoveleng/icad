"""Uniform random scores: the floor every metric is read against."""
import numpy as np

from ..detector import Detector


class RandomScore(Detector):
    PARAM_SCHEMA = {"seed": int}

    def score(self, data, train_len, params):
        # Seeded by the series' own content, so different series get different draws for one seed.
        mix = int(np.abs(data[: min(len(data), 1000)]).sum() * 1e6) % (2**31)
        return np.random.default_rng([params["seed"], mix, len(data)]).random(len(data))


DETECTOR = RandomScore
