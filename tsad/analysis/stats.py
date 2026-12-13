"""Statistics shared by every analysis; implemented once."""
import numpy as np


def bootstrap_mean(values, n: int, seed: int) -> dict:
    """Mean with a 95% percentile-bootstrap interval over series."""
    v = np.asarray(values, dtype=float)
    if len(v) == 0:
        return {"est": None, "lo": None, "hi": None, "se": None}
    rng = np.random.default_rng(seed)
    means = v[rng.integers(0, len(v), size=(n, len(v)))].mean(axis=1)
    return {"est": float(v.mean()), "lo": float(np.quantile(means, 0.025)),
            "hi": float(np.quantile(means, 0.975)), "se": float(means.std(ddof=1))}


def average_ranks(table: dict[str, dict[str, float]]) -> tuple[dict[str, float], int]:
    """table[cell][series] -> value (higher is better). Mean rank per cell (1 = best, ties share the mean rank)
    over the series every cell has; also returns how many series that is."""
    from scipy.stats import rankdata
    cells = list(table)
    common = sorted(set.intersection(*(set(table[c]) for c in cells))) if cells else []
    if not common:
        return {c: None for c in cells}, 0
    m = np.array([[table[c][s] for c in cells] for s in common])
    ranks = np.vstack([rankdata(-row, method="average") for row in m]).mean(axis=0)
    return dict(zip(cells, map(float, ranks))), len(common)
