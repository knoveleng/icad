"""Synthetic prior for in-context anomaly detection.

One sample is a (references, query, labels) triple. A random generating process (level, trend, up to three
seasonal components with random waveforms, an optional piecewise-constant component, autocorrelated noise,
optionally switching between an active and a quiet state)
produces `n_refs` reference windows and a query window. With `ref_placement: before` the single reference
directly precedes the query (after an optional gap) and is normal; with `around` each reference is a window at
a random distance on either side of the query, and may itself contain an unlabelled anomaly
(`p_ref_contaminated`), as a window drawn from an unlabelled real series would. Anomalies are interventions on that process inside a segment of the query (its amplitude,
period, waveform, noise level, level or phase is changed, or the output is overwritten), and the per-point
labels mark where an intervention is active. With probability `p_swap` the whole query comes from a different
process and is labelled anomalous everywhere: that case can only be solved by comparing with the reference.

Labels follow an annotation model, not the intervention alone. With probability `p_label_margin` the labels of
an anomaly extend a random margin beyond it on both sides, as hand-drawn ranges around an event do. With
probability `p_regime` the query also contains a persistent change (from a random point to the end of the
window, the process has a new level, noise level, slope or seasonal mechanism): the new behaviour is not an
anomaly, and only the onset of a level change is labelled (with probability `p_regime_onset`). Departures are
therefore anomalous where they return; a long anomaly is a departure that returns at a coarser resolution.
With probability `p_gap` the whole query sits at another operating point than its references: a new level,
sometimes a new spread and a slow drift across the window. That is not an anomaly either; anomalies inside such a
query keep their labels and scale with it.
With probability `p_outliers` the series has frequent point outliers: they are labelled in the query and
appear, unlabelled, in the references too (a reference is unlabelled data, not clean data).

All probabilities and ranges come from the `prior` config block.
"""
import numpy as np

SEASONAL_TYPES = ("amplitude", "frequency", "shape", "phase")
ANY_TYPES = ("spike", "level", "noise", "flat", "drift")


def _loguniform(rng, lo, hi):
    return float(np.exp(rng.uniform(np.log(lo), np.log(hi))))


def sample_process(rng, p: dict) -> dict:
    """Draw the parameters of one generating process."""
    n_seasonal = int(rng.choice(len(p["n_seasonal_probs"]), p=p["n_seasonal_probs"]))
    seasonal = []
    for _ in range(n_seasonal):
        harmonics = int(rng.integers(1, p["max_harmonics"] + 1))
        decay = rng.uniform(0.5, 2.0)
        seasonal.append({
            "period": _loguniform(rng, *p["period_range"]),
            "amp": _loguniform(rng, 0.3, 1.0),
            "coef": rng.normal(size=harmonics) / (1 + np.arange(harmonics)) ** decay,
            "phase": rng.uniform(0, 2 * np.pi, size=harmonics),
            "pulse": bool(rng.random() < p["p_pulse"]),       # narrow bump once per period (pulse train)
            "pulse_width": rng.uniform(0.02, 0.15),
        })
    steps = None
    if p["p_steps"] > 0 and rng.random() < p["p_steps"]:  # telemetry-like: a few discrete levels with random dwell times
        steps = {"levels": rng.normal(size=int(rng.integers(2, 7))) * _loguniform(rng, 0.3, 2.0),
                 "dwell": _loguniform(rng, *p["steps_dwell_range"]),
                 "quiet": bool(rng.random() < 0.5)}
    gate = None
    if p["p_gate"] > 0 and rng.random() < p["p_gate"]:  # activity that comes and goes: both states are normal
        gate = {"low": rng.uniform(*p["gate_low_range"]),
                "dwell": [_loguniform(rng, *p["gate_dwell_range"]) for _ in range(2)]}
    return {
        "seasonal": seasonal,
        "steps": steps,
        "gate": gate,
        "slope": rng.normal() * p["trend_scale"] if rng.random() < p["p_trend"] else 0.0,
        "noise": _loguniform(rng, *p["noise_range"]) * (1.0 if seasonal or steps else 3.0)
                 * (0.1 if steps and steps["quiet"] else 1.0),
        "ar": rng.uniform(0.3, 0.98) if rng.random() < p["p_ar"] else 0.0,
        "walk": _loguniform(rng, 0.005, 0.05) if rng.random() < p["p_walk"] else 0.0,
        "am_period": _loguniform(rng, 200, 4000) if rng.random() < p["p_am"] else 0.0,
        "am_depth": rng.uniform(0.1, 0.5),
    }


def _seasonal(comp: dict, t: np.ndarray) -> np.ndarray:
    x = 2 * np.pi * t / comp["period"]
    if comp["pulse"]:
        frac = (t / comp["period"] + comp["phase"][0] / (2 * np.pi)) % 1.0
        return comp["amp"] * np.exp(-0.5 * ((frac - 0.5) / comp["pulse_width"]) ** 2)
    k = 1 + np.arange(len(comp["coef"]))
    return comp["amp"] * (comp["coef"] * np.sin(np.outer(x, k) + comp["phase"])).sum(axis=1)


def _noise(rng, proc: dict, n: int) -> np.ndarray:
    e = rng.normal(size=n) * proc["noise"]
    if proc["ar"] > 0:  # AR(1), scaled to keep the marginal standard deviation at proc["noise"]
        out = np.empty(n)
        prev, a, s = e[0], proc["ar"], np.sqrt(1 - proc["ar"] ** 2)
        for i in range(n):
            prev = a * prev + s * e[i]
            out[i] = prev
        e = out
    if proc["walk"] > 0:
        e = e + np.cumsum(rng.normal(size=n) * proc["walk"])
    return e


def _steps(rng, steps: dict, n: int) -> np.ndarray:
    """A semi-Markov chain over the component's levels (a new realisation per window: the chain is stationary)."""
    out, i, level, n_levels = np.empty(n), 0, int(rng.integers(len(steps["levels"]))), len(steps["levels"])
    while i < n:
        dwell = int(rng.geometric(1.0 / steps["dwell"]))
        out[i:i + dwell] = steps["levels"][level]
        i += dwell
        level = (level + int(rng.integers(1, n_levels))) % n_levels
    return out


def _gate(rng, gate: dict, n: int) -> np.ndarray:
    """Amplitude over time of an intermittent process: 1 while active, gate["low"] while quiet (a new
    realisation per window)."""
    out, i, active = np.empty(n), 0, bool(rng.random() < 0.5)
    while i < n:
        dwell = int(rng.geometric(1.0 / gate["dwell"][int(active)]))
        out[i:i + dwell] = 1.0 if active else gate["low"]
        i, active = i + dwell, not active
    return out


def render(rng, proc: dict, t: np.ndarray, noise: bool = True) -> np.ndarray:
    """The process observed at (possibly non-integer, possibly warped) times t."""
    y = proc["slope"] * t
    for comp in proc["seasonal"]:
        y = y + _seasonal(comp, t)
    if proc["am_period"] > 0 and proc["seasonal"]:
        y = proc["slope"] * t + (y - proc["slope"] * t) * (1 + proc["am_depth"] * np.sin(2 * np.pi * t / proc["am_period"]))
    if not noise:
        return y
    if proc["steps"] is not None:
        y = y + _steps(rng, proc["steps"], len(t))
    y = y + _noise(rng, proc, len(t))
    if proc["gate"] is not None:
        y = proc["slope"] * t + (y - proc["slope"] * t) * _gate(rng, proc["gate"], len(t))
    return y


def _segment(rng, n: int, p: dict) -> tuple[int, int]:
    # an intervention active over the whole query: nothing inside the query marks its start, so it can only be
    # found by comparison with the reference (the draw is skipped at 0 to keep earlier runs reproducible)
    if p["p_full_window"] > 0 and rng.random() < p["p_full_window"]:
        return 0, n
    length = int(min(n, max(2, _loguniform(rng, p["segment_range"][0], p["segment_range"][1] * n))))
    start = int(rng.integers(0, n - length + 1))
    return start, start + length


def _intervene(rng, proc: dict, t: np.ndarray, y: np.ndarray, scale: float, p: dict, span=None, kinds=ANY_TYPES):
    """Apply one anomaly to query y (in place) and return the 0/1 mask of affected points and its kind. `span`
    fixes the affected segment (kinds must then leave out spike)."""
    n = len(y)
    kind = str(rng.choice(kinds + (SEASONAL_TYPES if proc["seasonal"] else ())))
    mask = np.zeros(n, dtype=bool)
    if kind == "spike":
        idx = rng.integers(0, n) + np.arange(int(rng.integers(1, 4)))
        idx = idx[idx < n]
        if p["p_spike_local"] > 0 and rng.random() < p["p_spike_local"]:  # sized by point-to-point variation
            size = rng.uniform(*p["spike_local_range"]) * (float(np.diff(y).std()) + 1e-6)
        else:
            size = rng.uniform(*p["spike_range"]) * scale
        y[idx] += rng.choice([-1, 1]) * size
        mask[idx] = True
        return mask, kind
    a, b = _segment(rng, n, p) if span is None else span
    mask[a:b] = True
    seg_t = t[a:b]
    if kind == "level":
        y[a:b] += rng.choice([-1, 1]) * rng.uniform(*p["shift_range"]) * scale
    elif kind == "drift":
        y[a:b] += rng.choice([-1, 1]) * rng.uniform(*p["shift_range"]) * scale * np.linspace(0, 1, b - a)
    elif kind == "noise":
        y[a:b] += rng.normal(size=b - a) * proc["noise"] * rng.uniform(*p["noise_burst_range"])
    elif kind == "flat":
        y[a:b] = y[a] + rng.normal(size=b - a) * proc["noise"] * 0.05
    else:  # an intervention on the seasonal mechanism: re-render the segment from a modified process
        alt = dict(proc, seasonal=[dict(c) for c in proc["seasonal"]])
        target = alt["seasonal"][int(rng.integers(len(alt["seasonal"])))]
        if kind == "amplitude":
            target["amp"] *= rng.uniform(0.05, 0.5) if rng.random() < 0.5 else rng.uniform(1.6, 3.0)
        elif kind == "shape":
            target["coef"] = rng.normal(size=len(target["coef"])) / (1 + np.arange(len(target["coef"])))
            target["phase"] = rng.uniform(0, 2 * np.pi, size=len(target["phase"]))
            target["pulse"] = not target["pulse"] if rng.random() < 0.3 else target["pulse"]
        elif kind == "frequency":  # warp time inside the segment, continuous at its start
            factor = rng.uniform(0.4, 0.8) if rng.random() < 0.5 else rng.uniform(1.25, 2.5)
            seg_t = seg_t[0] + (seg_t - seg_t[0]) * factor
        elif kind == "phase":
            seg_t = seg_t + rng.uniform(0.2, 0.8) * target["period"]
        clean_old = render(rng, proc, t[a:b], noise=False)
        y[a:b] += render(rng, alt, seg_t, noise=False) - clean_old  # keeps the query's own noise realisation
    return mask, kind


def _outliers(rng, y: np.ndarray, rate: float, size: float) -> np.ndarray:
    """Point outliers at a fraction `rate` of the points of y (in place); returns their 0/1 mask."""
    mask = rng.random(len(y)) < rate
    y[mask] += rng.choice([-1, 1], size=int(mask.sum())) * size * rng.uniform(0.7, 1.5, size=int(mask.sum()))
    return mask


def _annotate(rng, mask: np.ndarray, p: dict) -> np.ndarray:
    """The labels an annotator draws for an anomaly at `mask`: sometimes a range wider than the anomaly."""
    if p["p_label_margin"] > 0 and mask.any() and rng.random() < p["p_label_margin"]:
        margin = int(_loguniform(rng, *p["label_margin_range"]))
        return np.convolve(mask, np.ones(2 * margin + 1), mode="same") > 0
    return mask


def _regime(rng, proc: dict, t: np.ndarray, y: np.ndarray, scale: float, p: dict) -> np.ndarray:
    """A persistent change from a random point of query y (in place) to its end. Returns the labels: the first
    points of a level change, sometimes; nothing otherwise."""
    n = len(y)
    start = int(rng.integers(1, n))
    _, kind = _intervene(rng, proc, t, y, scale, p, span=(start, n), kinds=("level", "noise", "drift"))
    mask = np.zeros(n, dtype=bool)
    if kind == "level" and rng.random() < p["p_regime_onset"]:
        mask[start:start + int(rng.integers(1, p["regime_onset_max"] + 1))] = True
    return mask


def _gap(rng, y: np.ndarray, scale: float, p: dict) -> np.ndarray:
    """Query y moved to another operating point: offset by a multiple of the reference's spread, sometimes rescaled
    around its median and sometimes with a linear drift over the window."""
    centre = np.median(y)
    gain = _loguniform(rng, *p["gap_gain_range"]) if rng.random() < p["p_gap_gain"] else 1.0
    out = (y - centre) * gain + centre + rng.choice([-1, 1]) * _loguniform(rng, *p["gap_offset_range"]) * scale
    if rng.random() < p["p_gap_drift"]:
        out = out + rng.choice([-1, 1]) * _loguniform(rng, *p["gap_drift_range"]) * scale * np.linspace(0, 1, len(y))
    return out


def sample(rng, p: dict) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    """One training triple: references (n_refs, R), query (L,), labels (L,) as float32."""
    R, L, K = p["ref_len"], p["query_len"], p["n_refs"]
    proc = sample_process(rng, p)
    t0 = rng.uniform(0, 10000)
    if p["ref_placement"] == "before":
        if K != 1:
            raise ValueError("prior.ref_placement=before supports n_refs=1 only")
        gap = 0 if rng.random() < p["p_contiguous"] else int(_loguniform(rng, 1, p["max_gap"]))
        t_refs, t_query, gaps = [t0 + np.arange(R)], t0 + R + gap + np.arange(L), [0]
    else:  # around: each reference at a uniform random distance before or after the query
        t_query = t0 + np.arange(L)
        gaps = [int(rng.integers(0, p["max_gap"] + 1)) for _ in range(K)]
        t_refs = [(t0 - g - R if rng.random() < 0.5 else t0 + L + g) + np.arange(R) for g in gaps]
    refs = [render(rng, proc, t) for t in t_refs]
    scale = float(refs[0].std()) + 1e-6
    labels = np.zeros(L, dtype=bool)
    if rng.random() < p["p_swap"]:  # the whole query follows another process: only the reference reveals it
        other = sample_process(rng, p)
        query = render(rng, other, t_query)
        query = (query - query.mean()) / (query.std() + 1e-6) * scale * rng.uniform(0.7, 1.4) + refs[0].mean()
        labels[:] = True
    else:
        query = render(rng, proc, t_query)
        n_anomalies = int(rng.choice(len(p["n_anomaly_probs"]), p=p["n_anomaly_probs"]))
        for _ in range(n_anomalies):
            labels |= _annotate(rng, _intervene(rng, proc, t_query, query, scale, p)[0], p)
        if p["p_regime"] > 0 and rng.random() < p["p_regime"]:
            labels |= _annotate(rng, _regime(rng, proc, t_query, query, scale, p), p)
        if p["p_outliers"] > 0 and rng.random() < p["p_outliers"]:  # a property of the series: frequent outliers
            rate = _loguniform(rng, *p["outlier_rate_range"])
            if rng.random() < p["p_spike_local"]:
                size = rng.uniform(*p["spike_local_range"]) * (float(np.diff(query).std()) + 1e-6)
            else:
                size = rng.uniform(*p["spike_range"]) * scale
            labels |= _outliers(rng, query, rate, size)
            for ref in refs:
                if rng.random() < p["p_outliers_in_ref"]:
                    _outliers(rng, ref, rate, size)
        if p["p_gap"] > 0 and rng.random() < p["p_gap"]:  # the draw is skipped at 0 to keep earlier runs reproducible
            query = _gap(rng, query, scale, p)
    for ref, t_ref, gap in zip(refs, t_refs, gaps):
        if p["ref_placement"] == "around" and proc["walk"] > 0:  # a random walk has moved on by the gap
            ref += rng.normal() * proc["walk"] * np.sqrt(gap + R)
        if p["p_ref_contaminated"] > 0 and rng.random() < p["p_ref_contaminated"]:  # unlabelled anomaly
            _intervene(rng, proc, t_ref, ref, scale, p)
    # random affine map: the detector must not depend on units
    gain, offset = _loguniform(rng, 0.01, 100) * rng.choice([-1, 1]), rng.normal() * 10
    return ((np.stack(refs) * gain + offset).astype(np.float32), (query * gain + offset).astype(np.float32),
            labels.astype(np.float32))


def batch(seed_seq, p: dict, size: int):
    rng = np.random.default_rng(seed_seq)
    refs, queries, labels = zip(*(sample(rng, p) for _ in range(size)))
    return np.stack(refs), np.stack(queries), np.stack(labels)
