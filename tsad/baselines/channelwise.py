"""A univariate detector applied to each channel on its own; the series score is the mean over channels.

`params.member` is the id of another entry, built as it would be on the univariate track. This is how a univariate
foundation model is commonly run on multivariate data when its multivariate variant does not fit in memory.
"""
import numpy as np

from .. import detector as registry
from ..detector import Detector


class Channelwise(Detector):
    PARAM_SCHEMA = {"member": str}

    def resolve(self, params, track, config):
        self._member, resolved = registry.build(config, params["member"], "U")
        return {**params, "resolved": resolved}

    def score(self, data, train_len, params):
        return np.mean([np.asarray(self._member.score(data[:, [c]], train_len, params["resolved"]), dtype=float).ravel()
                        for c in range(data.shape[1])], axis=0)


DETECTOR = Channelwise
