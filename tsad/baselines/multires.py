"""Another detector run inside the model-independent steps of our inference pipeline: several resolutions and
trust in the prefix. Answers how much of our result those steps would give to a baseline.

`params.member` is the id of another entry, built as it would be on the track. `params.scales` lists downsampling
factors (1 = the series as it is). At k > 1 the member scores the block means and the block extremes, as our
pipeline does (InContext._pool), and the two are averaged. A resolution at which the series is shorter than
`min_len` points, or on which the member raises a ValueError, is left out. Each resolution's score is scaled to [0, 1] before the mean over resolutions,
because a baseline's errors on block means and on raw points are not on one scale. With `params.trust_prefix`,
a prefix of at least `2 * min_len` points receives the lowest score of the series, the rule of our pipeline.
"""
import numpy as np

from .. import detector as registry
from ..detector import Detector
from ..detectors.icad import InContext


class MultiRes(Detector):
    PARAM_SCHEMA = {"member": str, "scales": list, "trust_prefix": bool, "min_len": int}

    def resolve(self, params, track, config):
        if 1 not in params["scales"]:
            raise ValueError("scales must include 1")
        self._member, resolved = registry.build(config, params["member"], track)
        return {**params, "resolved": resolved}

    def _run(self, data, train_len, params):
        return np.asarray(self._member.score(data, train_len, params["resolved"]), dtype=float).ravel()

    def score(self, data, train_len, params):
        T, per_scale = len(data), []
        for k in params["scales"]:
            if k > 1 and T // k < params["min_len"]:
                continue
            if k == 1:
                coarse = self._run(data, train_len, params)
            else:
                n = (T // k) * k
                try:
                    coarse = np.mean([self._run(InContext._pool(data[:n], k, how), train_len // k, params)
                                      for how in ("mean", "extreme")], axis=0)
                except ValueError:  # the member cannot run on a series this short (its own windowing): leave the resolution out
                    continue
            span = coarse.max() - coarse.min()
            coarse = (coarse - coarse.min()) / span if span > 0 else np.zeros_like(coarse)
            fine = np.repeat(coarse, k)
            per_scale.append(np.pad(fine, (0, T - len(fine)), mode="edge"))
        score = np.mean(per_scale, axis=0)
        if params["trust_prefix"] and 2 * params["min_len"] <= train_len < T:
            score[:train_len] = score.min()
        return score


DETECTOR = MultiRes
