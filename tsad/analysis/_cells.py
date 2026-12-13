"""Per-series values of one detector entry from the metric cache; shared by every analysis that compares entries.

Reads the cache only: a series without a cached metric is simply absent from the result.
"""
import pandas as pd

from .. import cache, cli, data, detector


def cached_metrics(config, track, cell, names, region="full", untrained_ok=False) -> dict:
    """series name -> the cached metrics payload of entry `cell` (metrics, seconds, peak GPU memory, ...).
    untrained_ok: an entry whose checkpoint does not exist has no results (development studies list such entries)."""
    try:
        _, params = detector.build(config, cell, track)
    except FileNotFoundError:
        if untrained_ok:
            return {}
        raise
    out = {}
    for n in names:
        digest = cache.content_digest(data.series_path(config, track, n))
        k = cli.metrics_key(config, cli.score_key(config, cell, params, digest, region), track)
        if cache.has_metrics(k):
            out[n] = cache.load_metrics(k)
    return out


def headline(config, track, cell, names, region="full", untrained_ok=False) -> pd.Series:
    """series name -> headline metric of entry `cell`, for the series that have one."""
    found = cached_metrics(config, track, cell, names, region, untrained_ok)
    return pd.Series({n: m["metrics"][config["study"]["headline"]] for n, m in found.items()}, dtype=float)
