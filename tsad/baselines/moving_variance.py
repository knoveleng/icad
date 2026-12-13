"""Moving-window variance: one of the two one-line baselines that general foundation models were shown not to
beat significantly on TSB-AD-U ("When Foundation Models are One-Liners", ICLR 2026)."""
import numpy as np
import pandas as pd

from ..detector import Detector
from ._common import znorm_channels


class MovingVariance(Detector):
    PARAM_SCHEMA = {"window": int, "align": str}  # align: center | trailing (trailing is causal)

    def score(self, data, train_len, params):
        if params["align"] not in ("center", "trailing"):
            raise ValueError(f"align must be center or trailing, got {params['align']!r}")
        z = pd.DataFrame(znorm_channels(data))
        var = z.rolling(params["window"], min_periods=1, center=params["align"] == "center").var(ddof=0)
        return var.fillna(0.0).to_numpy().mean(axis=1)


DETECTOR = MovingVariance
