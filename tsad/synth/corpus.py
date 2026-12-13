"""Real unlabelled series as a second source of training samples: normal behaviour comes from the corpus and
anomalies are injected into the query.

  python -m tsad.synth.corpus          # one-off build: corpus.source (arrow shards) -> corpus.built/

A sample has the same form as the synthetic prior's: (references (K, R), query (L,), labels (L,)). A series is
drawn (datasets weighted by size^group_power), mean-pooled by a random power-of-two factor, and a query window and
reference windows are cut from it, placed as `prior.ref_placement` says. Injected anomalies need no knowledge of
the generating process: they overwrite, rescale, warp or replace a segment of the query (`corpus.kinds`). The
corpus itself is unlabelled and may contain real anomalies; they stay unlabelled, as contamination.

Sizes, counts and segment lengths of the injections reuse the `prior` block, so the two sources differ only in
where normal behaviour comes from.
"""
import argparse
import glob
import json
import re

import numpy as np

from .. import cache
from . import prior

KINDS = ("spike", "level", "drift", "noise", "flat", "amplitude", "warp", "foreign", "donor", "reverse", "smooth")


def group_of(item_id: str) -> str:
    """Dataset name of a UTSD item id (the id without its trailing counters)."""
    return re.sub(r"[_\-]?\d+$", "", re.sub(r"(_\d+)+$", "", item_id))


def build(config) -> dict:
    """Concatenate every usable series into one float32 file with an index. Returns the build summary."""
    import pyarrow as pa
    c = config["corpus"]
    out = cache.ROOT / c["built"]
    out.mkdir(parents=True, exist_ok=True)
    lengths, groups, kept, dropped = [], [], {}, {}
    with open(out / "values.f32", "wb") as sink:
        for path in sorted(glob.glob(str(cache.ROOT / c["source"] / "*.arrow"))):
            with pa.memory_map(path) as src:
                table = pa.ipc.open_stream(src).read_all()
            for item, target in zip(table.column("item_id").to_pylist(), table.column("target")):
                group = group_of(item)
                x = target.values.to_numpy(zero_copy_only=False).astype(np.float32)
                if group in c["exclude"] or len(x) < c["min_length"] or not np.isfinite(x).all() or x.std() == 0:
                    dropped[group] = dropped.get(group, 0) + 1
                    continue
                sink.write(x.tobytes())
                lengths.append(len(x))
                groups.append(group)
                kept[group] = kept.get(group, 0) + len(x)
    names = sorted(kept)
    np.savez(out / "index.npz", lengths=np.array(lengths, dtype=np.int64),
             group=np.array([names.index(g) for g in groups], dtype=np.int32), names=np.array(names))
    summary = {"series": len(lengths), "points": int(sum(lengths)), "points_by_dataset": kept,
               "series_dropped_by_dataset": dropped, "digest": cache.content_digest(out / "values.f32")}
    (out / "summary.json").write_text(json.dumps(summary, indent=2))
    return summary


class Corpus:
    """Memory-mapped view of a built corpus, with the sampling weights."""

    def __init__(self, config):
        c = config["corpus"]
        root = cache.ROOT / c["built"]
        if not (root / "index.npz").exists():
            raise FileNotFoundError(f"{root} is not built; run `python -m tsad.synth.corpus`")
        self.values = np.memmap(root / "values.f32", dtype=np.float32, mode="r")
        index = np.load(root / "index.npz")
        self.lengths = index["lengths"]
        self.offsets = np.concatenate([[0], np.cumsum(self.lengths)[:-1]])
        self.digest = json.loads((root / "summary.json").read_text())["digest"]
        self.members, weights = [], []
        for g in range(len(index["names"])):
            idx = np.flatnonzero(index["group"] == g)
            self.members.append((idx, self.lengths[idx] / self.lengths[idx].sum()))
            weights.append(float(self.lengths[idx].sum()) ** c["group_power"])
        self.group_weights = np.array(weights) / sum(weights)

    def draw_series(self, rng, need: int, max_scale: int):
        """A series index and a power-of-two pooling factor that leaves at least `need` points."""
        idx, w = self.members[int(rng.choice(len(self.members), p=self.group_weights))]
        s = int(rng.choice(idx, p=w))
        usable = int(np.log2(max(1, min(max_scale, self.lengths[s] // need))))
        return s, 2 ** int(rng.integers(0, usable + 1))

    def window(self, s: int, k: int, start: int, n: int) -> np.ndarray:
        a = self.offsets[s] + start * k
        return np.asarray(self.values[a:a + n * k], dtype=np.float64).reshape(n, k).mean(axis=1)


def _elsewhere(rng, m: int, q0: int, L: int, R: int) -> int:
    """A window start in a series of length m that does not overlap the query [q0, q0 + L), where one exists."""
    left, right = max(0, q0 - R + 1), max(0, m - R - q0 - L + 1)
    if left + right == 0:
        return int(rng.integers(0, m - R + 1))
    u = int(rng.integers(0, left + right))
    return u if u < left else q0 + L + (u - left)


def _inject(rng, corpus, y, scale, p, c, s, k, q0) -> np.ndarray:
    """Apply one injected anomaly to query y (in place); returns the 0/1 mask of affected points (all zero if
    the change turned out to be invisible)."""
    n, before = len(y), y.copy()
    kind = str(rng.choice(c["kinds"]))
    mask = np.zeros(n, dtype=bool)
    noise_level = max(float(np.diff(y).std()) / np.sqrt(2), 1e-3 * scale)
    if kind == "spike":
        idx = rng.integers(0, n) + np.arange(int(rng.integers(1, 4)))
        idx = idx[idx < n]
        if rng.random() < p["p_spike_local"]:
            size = rng.uniform(*p["spike_local_range"]) * (float(np.diff(y).std()) + 1e-6)
        else:
            size = rng.uniform(*p["spike_range"]) * scale
        y[idx] += rng.choice([-1, 1]) * size
        mask[idx] = True
        return mask
    a, b = prior._segment(rng, n, p)
    seg, m = y[a:b].copy(), b - a
    if kind == "level":
        y[a:b] += rng.choice([-1, 1]) * rng.uniform(*p["shift_range"]) * scale
    elif kind == "drift":
        y[a:b] += rng.choice([-1, 1]) * rng.uniform(*p["shift_range"]) * scale * np.linspace(0, 1, m)
    elif kind == "noise":
        y[a:b] += rng.normal(size=m) * noise_level * rng.uniform(*p["noise_burst_range"])
    elif kind == "flat":
        y[a:b] = seg[0] + rng.normal(size=m) * noise_level * 0.05
    elif kind == "amplitude":  # rescale the segment's deviation from the line through its end points
        line = np.linspace(seg[0], seg[-1], m)
        factor = rng.uniform(0.05, 0.5) if rng.random() < 0.5 else rng.uniform(1.6, 3.0)
        y[a:b] = line + (seg - line) * factor
    elif kind == "warp":  # play the following points faster or slower inside the segment
        factor = rng.uniform(0.4, 0.8) if rng.random() < 0.5 else rng.uniform(1.25, 2.5)
        span = int(min(n - a, max(2, round(m * factor))))
        y[a:b] = np.interp(np.linspace(0, span - 1, m), np.arange(span), y[a:a + span])
    elif kind == "reverse":
        y[a:b] = seg[::-1]
    elif kind == "smooth":
        width = int(rng.integers(3, 26))
        y[a:b] = np.convolve(np.pad(seg, width, mode="edge"), np.ones(width) / width, mode="same")[width:-width]
    else:  # foreign: the same series at another time; donor: another series, matched in level and spread
        if kind == "foreign":
            length = corpus.lengths[s] // k
            other = corpus.window(s, k, _elsewhere(rng, length, q0, n, m), m)
            y[a:b] = other - other.mean() + seg.mean()
        else:
            s2, k2 = corpus.draw_series(rng, m, c["max_scale"])
            other = corpus.window(s2, k2, int(rng.integers(0, corpus.lengths[s2] // k2 - m + 1)), m)
            y[a:b] = (other - other.mean()) / (other.std() + 1e-9) * (seg.std() + 0.1 * scale) + seg.mean()
    if np.abs(y[a:b] - before[a:b]).mean() < 0.5 * noise_level:  # nothing to see: undo, no label
        y[:] = before
        return mask
    mask[a:b] = True
    return mask


def sample(rng, corpus: Corpus, p: dict, c: dict):
    """One training triple from the corpus: references (n_refs, R), query (L,), labels (L,) as float32."""
    R, L, K = p["ref_len"], p["query_len"], p["n_refs"]
    while True:
        s, k = corpus.draw_series(rng, R + L, c["max_scale"])
        m = corpus.lengths[s] // k
        contiguous = p["ref_placement"] == "before" and rng.random() < p["p_contiguous"]
        # the query leaves room for one reference before it or after it (m >= R + L)
        q0 = int(rng.integers(R, m - L + 1)) if contiguous or rng.random() < 0.5 else int(rng.integers(0, m - L - R + 1))
        if contiguous:
            starts = [q0 - R]
        else:
            starts = [_elsewhere(rng, m, q0, L, R) for _ in range(K)]
        query, refs = corpus.window(s, k, q0, L), [corpus.window(s, k, r0, R) for r0 in starts]
        if query.std() > 0 or any(r.std() > 0 for r in refs):  # skip stretches where nothing happens at all
            break
    scale = float(refs[0].std()) or float(query.std())
    labels = np.zeros(L, dtype=bool)
    if rng.random() < p["p_swap"]:  # the whole query comes from another series
        s2, k2 = corpus.draw_series(rng, L, c["max_scale"])
        other = corpus.window(s2, k2, int(rng.integers(0, corpus.lengths[s2] // k2 - L + 1)), L)
        query = (other - other.mean()) / (other.std() + 1e-9) * scale * rng.uniform(0.7, 1.4) + refs[0].mean()
        labels[:] = True
    else:
        for _ in range(int(rng.choice(len(p["n_anomaly_probs"]), p=p["n_anomaly_probs"]))):
            labels |= prior._annotate(rng, _inject(rng, corpus, query, scale, p, c, s, k, q0), p)
    for ref, r0 in zip(refs, starts):
        if p["p_ref_contaminated"] > 0 and rng.random() < p["p_ref_contaminated"]:
            _inject(rng, corpus, ref, scale, p, c, s, k, r0)
    gain, offset = prior._loguniform(rng, 0.01, 100) * rng.choice([-1, 1]), rng.normal() * 10
    return ((np.stack(refs) * gain + offset).astype(np.float32), (query * gain + offset).astype(np.float32),
            labels.astype(np.float32))


def batch(seed_seq, config: dict, size: int, corpus: Corpus | None, p_real: float | None = None):
    """A training batch: each sample comes from the corpus with probability corpus.p_real (or `p_real`), else
    from the synthetic prior."""
    rng = np.random.default_rng(seed_seq)
    p, c = config["prior"], config["corpus"]
    p_real = c["p_real"] if p_real is None else p_real
    draw = lambda: sample(rng, corpus, p, c) if p_real > 0 and rng.random() < p_real else prior.sample(rng, p)
    refs, queries, labels = zip(*(draw() for _ in range(size)))
    return np.stack(refs), np.stack(queries), np.stack(labels)


def main():
    from .. import cli
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--set", dest="overrides", action="append", default=[])
    summary = build(cli.load_config(overrides=parser.parse_args().overrides))
    print(json.dumps({k: v for k, v in summary.items() if k != "series_dropped_by_dataset"}, indent=2))


if __name__ == "__main__":
    main()
