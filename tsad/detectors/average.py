"""Mean of the scores of other detector entries (`detectors.<id>.params.members`, a list of entry ids).

Each member is built and run as it would be on its own, so its parameters (and checkpoint) enter this entry's
cache key. Used for averages over training seeds or over models trained on different priors.
"""
import numpy as np

from .. import detector as registry
from ..detector import Detector


class Average(Detector):
    PARAM_SCHEMA = {"members": list}

    def resolve(self, params, track, config):
        built = [registry.build(config, member, track) for member in params["members"]]
        self._members = [instance for instance, _ in built]
        return {**params, "resolved": [resolved for _, resolved in built]}

    def score(self, data, train_len, params):
        return np.mean([member.score(data, train_len, resolved)
                        for member, resolved in zip(self._members, params["resolved"])], axis=0)


DETECTOR = Average
