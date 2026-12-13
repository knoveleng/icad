"""Our in-context detector applied to a full series.

The series is cut into overlapping query windows; each is scored against a reference of normal data and the
per-point probabilities of overlapping windows are averaged. Channels are scored independently and averaged.

params.reference chooses where the reference comes from:
  prefix    the end of the series' anomaly-free training prefix (the same data semi-supervised baselines train on)
  previous  the window immediately before the query (label-free, adapts to drift, can be contaminated)
  random    windows drawn uniformly from the whole series, not overlapping the query where the series is long
            enough (label-free, can be contaminated). A model trained with K reference windows reads K of them
            at once; params.n_refs is the number of such draws.
  mixed     the n_refs random draws plus one more draw that contains the previous window.
  train     windows drawn uniformly from the anomaly-free training prefix (n_refs draws); where the prefix is
            shorter than two reference windows (short prefixes, coarse resolutions) it falls back to random.

With several draws, params.ref_combine merges their per-point probabilities, channel by channel: mean; min (a
point is normal if any reference explains it, so behaviour that recurs anywhere in the series stops being
flagged); or qNN, the NN-th percentile over draws (a minimum that tolerates a few misleading references).
params.fallback_combine (optional) replaces ref_combine wherever `reference: train` has to fall back to random
windows, which unlike the prefix may contain anomalies.
params.trust_prefix (optional): where the training prefix holds at least two reference windows, its own points
get the series' lowest score, since the benchmark gives that prefix as normal data (shorter prefixes are the
benchmark's 500-point floor and can contain labelled anomalies).
params.min_distinct (optional) leaves out channels with fewer distinct values than this (e.g. 3: constant and
two-valued channels such as command flags, which are context, not measurements); if no channel qualifies, all
are scored. params.discrete_below (optional) then leaves out, among the channels that remain, those with fewer
distinct values than this (e.g. 32: setpoints and other few-level signals), unless that would leave none.
params.align_shift (optional, 0 = off): a channel whose data after the training prefix has a median more than this
many prefix standard deviations from the prefix's median is at another operating point than its reference. It is
scored a second time with the data after the prefix moved back onto the prefix's median (and, with
params.align_gain, rescaled to the prefix's median absolute deviation), and each point keeps the lower of its two
scores: a state that holds for most of the data after the prefix is normal. Other channels are untouched.
params.cross_views (optional, 0 = off; needs a prefix of two reference windows and two varying channels): for each
channel, what the other channels do not explain is scored as a further channel. Channels are standardised on the
prefix; the residual of a ridge regression of each channel on all the others (strength = this value, in units of the
channels' variance) comes from the inverse covariance. The fit is crossed over the two halves of the prefix, so that
prefix residuals are out of sample like those of the data after it, which uses the mean of the two fits.
params.split_prefix (optional): no query window crosses the end of the training prefix where both sides hold at
least one window at that resolution, so a change of operating point at that boundary is never a step inside a query.
params.split_short (optional, with split_prefix) says what happens at a resolution where the data after the prefix is
shorter than one window: cross (default; windows cross the boundary there) or skip (the resolution is left out, the
finest one excepted when none would remain; only where the prefix holds two reference windows, as for split_prefix).

params.scales lists downsampling factors. The model is applied at each and the upsampled scores are
combined (params.combine: mean | max), so anomalies and periods longer than one window are still seen.
params.pool (optional, default mean) is how a block of k points becomes one: mean; extreme (the point farthest
from the mean of the block and its two neighbours, so a one-point spike survives at every resolution); or both
(the two score tracks are averaged at each resolution).
"""
import numpy as np
import torch

from .. import cache
from ..detector import Detector


class InContext(Detector):
    _loaded: dict = {}  # checkpoint digest -> (model, R, L, K): one load per process, reused across series
    PARAM_SCHEMA = {"checkpoint": str, "reference": str, "n_refs": int, "ref_combine": str, "stride": int, "batch_size": int,
                    "scales": list, "combine": str, "pool": str, "fallback_combine": str,
                    "min_distinct": int, "trust_prefix": bool, "ref_select": str, "calibrate": str, "channel_power": int,
                    "discrete_below": int, "align_shift": float, "align_gain": bool,
                    "split_prefix": bool, "cross_views": float, "split_short": str}
    OPTIONAL = {"pool": "mean", "fallback_combine": None, "min_distinct": 0, "trust_prefix": False, "ref_select": "random",
                "calibrate": None, "channel_power": 1, "discrete_below": 0, "align_shift": 0.0, "align_gain": False,
                "split_prefix": False, "cross_views": 0.0, "split_short": "cross"}

    def resolve(self, params, track, config):
        path = cache.ROOT / params["checkpoint"]
        if not path.exists():
            raise FileNotFoundError(f"checkpoint {path} not found; train it with `python -m tsad.train`")
        if params["combine"] not in ("mean", "max") or 1 not in params["scales"]:
            raise ValueError("combine must be mean or max, and scales must include 1")
        if params["reference"] not in ("prefix", "previous", "random", "mixed", "train"):
            raise ValueError(f"reference must be prefix, previous, random, mixed or train, got {params['reference']!r}")
        if params["n_refs"] != 1 and params["reference"] not in ("random", "mixed", "train"):
            raise ValueError("n_refs applies to reference: random, mixed and train only; set it to 1 otherwise")
        for combine in (params["ref_combine"], params.get("fallback_combine", "mean")):
            if combine not in ("mean", "min") and not (len(combine) == 3 and combine[0] == "q" and combine[1:].isdigit()):
                raise ValueError(f"ref_combine and fallback_combine must be mean, min or qNN (a percentile), got {combine!r}")
        if "fallback_combine" in params and params["reference"] != "train":
            raise ValueError("fallback_combine applies to reference: train only")
        if params.get("pool", "mean") not in ("mean", "extreme", "both"):
            raise ValueError(f"pool must be mean, extreme or both, got {params['pool']!r}")
        if params.get("ref_select", "random") not in ("random", "nearest"):
            raise ValueError(f"ref_select must be random or nearest, got {params['ref_select']!r}")
        if params.get("ref_select", "random") == "nearest" and params["reference"] != "train":
            raise ValueError("ref_select: nearest applies to reference: train only")
        calibrate = params.get("calibrate")
        if calibrate is not None and not (params["reference"] == "train" and len(calibrate) == 3 and calibrate[0] == "q"
                                          and calibrate[1:].isdigit()):
            raise ValueError(f"calibrate must be qNN (a percentile) with reference: train, got {calibrate!r}")
        if params.get("split_short", "cross") not in ("cross", "skip"):
            raise ValueError(f"split_short must be cross or skip, got {params['split_short']!r}")
        if params.get("channel_power", 1) < 1:
            raise ValueError("channel_power must be at least 1")
        # defaults are dropped so that earlier cache keys stay valid
        params = {k: v for k, v in params.items()
                  if (k, v) not in (("pool", "mean"), ("min_distinct", 0), ("trust_prefix", False), ("ref_select", "random"),
                                    ("channel_power", 1), ("discrete_below", 0), ("align_shift", 0.0), ("align_gain", False),
                                    ("split_prefix", False), ("cross_views", 0.0), ("split_short", "cross"))}
        return {**params, "checkpoint_digest": cache.content_digest(path)}

    def _load(self, params):
        from ..train import build_model
        ckpt = torch.load(cache.ROOT / params["checkpoint"], map_location="cuda", weights_only=True)
        model = build_model(ckpt["config"]).cuda().eval()
        model.load_state_dict(ckpt["model"])
        prior = ckpt["config"]["prior"]
        return model, prior["ref_len"], prior["query_len"], prior.get("n_refs", 1)  # pilots 1-2 predate n_refs

    @staticmethod
    def _pool(data, k, how):
        """(n, C) -> (n // k, C); n is a multiple of k."""
        blocks = data.reshape(len(data) // k, k, -1)
        means = blocks.mean(axis=1)
        if how == "mean":
            return means
        padded = np.pad(means, ((1, 1), (0, 0)), mode="edge")
        centre = (padded[:-2] + padded[1:-1] + padded[2:]) / 3
        pick = np.abs(blocks - centre[:, None]).argmax(axis=1)
        return np.take_along_axis(blocks, pick[:, None], axis=1)[:, 0]

    @staticmethod
    def _reference_starts(starts, n, R, L, K, train_len, mode):
        """(len(starts), K) start indices of the reference windows for each query window of a series of length n."""
        if mode == "train" and min(train_len, n) >= 2 * R:  # any window inside the prefix; it is free of anomalies
            return np.random.randint(0, min(train_len, n) - R + 1, size=(len(starts), K))
        if mode not in ("random", "train"):
            if K != 1:
                raise ValueError(f"reference: {mode} gives one window; this model reads {K}. Use reference: random")
            one = np.full(len(starts), max(0, min(train_len, n) - R)) if mode == "prefix" else np.maximum(starts - R, 0)
            return one[:, None]
        draw = lambda size: np.random.randint(0, n - R + 1, size=size)
        ref, q = draw((len(starts), K)), starts[:, None]
        if n >= 2 * (R + L):  # room for references that do not overlap the query
            for _ in range(20):
                overlap = (ref > q - R) & (ref < q + L)
                if not overlap.any():
                    break
                ref[overlap] = draw(int(overlap.sum()))
        return ref

    @staticmethod
    def _nearest_starts(x, starts, R, limit, n_refs, bins=32, max_candidates=8192):
        """(n_refs, len(starts), 1) starts of the prefix windows most similar to each query window of one channel.

        Windows are compared by a sketch (means over `bins` equal blocks, in units of the prefix's spread). The nearest
        window is taken first, then the nearest one at least R // 4 away from those already taken, and so on; when the
        prefix runs out of such windows the rest are drawn at random.
        """
        step = max(1, -(-(limit - R + 1) // max_candidates))
        candidates = torch.arange(0, limit - R + 1, step, device=x.device)
        centre, spread = x[:limit].median(), x[:limit].std() + 1e-6
        sketch = lambda at: ((x.unfold(0, R, 1)[at] - centre) / spread).reshape(len(at), bins, R // bins).mean(dim=2)
        queries = torch.as_tensor(starts, device=x.device)
        distance = torch.cdist(sketch(queries), sketch(candidates))
        distance[queries[:, None] == candidates[None, :]] = float("inf")  # a query inside the prefix is not its own reference
        gap, rows, picks = max(1, (R // 4) // step), torch.arange(len(starts), device=x.device), []
        offsets = torch.arange(-gap + 1, gap, device=x.device)
        for _ in range(n_refs):
            best, at = distance.min(dim=1)
            at = torch.where(torch.isinf(best), torch.randint(0, len(candidates), at.shape, device=x.device), at)
            picks.append(candidates[at])
            near = (at[:, None] + offsets[None, :]).clamp(0, len(candidates) - 1)
            distance[rows[:, None], near] = float("inf")
        return torch.stack(picks)[:, :, None].cpu().numpy()

    @staticmethod
    def _apart_starts(starts, R, L, limit):
        """A random prefix window for each query, at least `gap` points away from it on either side (limit >= 4 * R).

        The gap is a quarter of the prefix, reduced where needed so that every query window has such a window.
        """
        gap = min(limit // 4, (limit - 3 * R) // 2)
        below = np.maximum(0, starts - gap - R + 1)  # starts 0 .. s - gap - R
        above_from = starts + L + gap
        above = np.maximum(0, limit - R - above_from + 1)
        u = np.floor(np.random.rand(len(starts)) * (below + above)).astype(int)
        return np.where(u < below, u, above_from + u - below)

    @torch.no_grad()
    def _score_at(self, model, R, L, K, data, train_len, params):
        """Per-point anomaly probability of each channel of one (possibly downsampled) series, averaged over windows.

        Returns (channels, T) and the number of leading points that form a calibration sample (0: none). With
        `calibrate`, windows inside a prefix of at least 4 * R points are scored against prefix windows far from
        them, so their scores show how often this channel raises an alarm on data known to be normal.
        """
        T, stride = len(data), params["stride"]
        pad = max(0, max(L, R) - T)  # short series: extend to the right with the last value
        n, mode = T + pad, params["reference"]
        tile = lambda lo, hi: np.unique(np.append(np.arange(lo, hi - L + 1, stride), hi - L))
        if params.get("split_prefix", False) and 2 * R <= train_len and L <= train_len <= n - L:
            starts = np.concatenate([tile(0, train_len), tile(train_len, n)])
        else:
            starts = tile(0, n)
        if mode in ("random", "mixed", "train"):
            drawn = "train" if mode == "train" else "random"
            draws = [self._reference_starts(starts, n, R, L, K, train_len, drawn) for _ in range(params["n_refs"])]
            if mode == "mixed":
                with_previous = self._reference_starts(starts, n, R, L, K, train_len, "random")
                with_previous[:, 0] = np.maximum(starts - R, 0)
                draws.append(with_previous)
        else:
            draws = [self._reference_starts(starts, n, R, L, K, train_len, mode)]
        limit, calibration = min(train_len, n), 0
        if params.get("calibrate") is not None and mode == "train" and K == 1 and limit >= 4 * R:
            inside = starts + L <= limit
            draws = [np.where(inside, self._apart_starts(starts, R, L, limit), d[:, 0])[:, None] for d in draws]
            calibration = limit - L
        nearest = (params.get("ref_select", "random") == "nearest" and mode == "train" and K == 1 and L == R
                   and min(train_len, n) >= 2 * R)
        per_channel = []
        for channel in range(data.shape[1]):
            x = torch.as_tensor(np.pad(data[:, channel], (0, pad), mode="edge"), dtype=torch.float32, device="cuda")
            q_windows, r_windows = x.unfold(0, L, 1), x.unfold(0, R, 1)
            channel_draws = self._nearest_starts(x, starts, R, min(train_len, n), params["n_refs"]) if nearest else draws
            tracks = []
            for ref_starts in channel_draws:
                total = torch.zeros(n, device="cuda")
                count = torch.zeros(n, device="cuda")
                for i in range(0, len(starts), params["batch_size"]):
                    s = torch.as_tensor(starts[i:i + params["batch_size"]], device="cuda")
                    r = torch.as_tensor(ref_starts[i:i + params["batch_size"]], device="cuda")
                    with torch.autocast("cuda", dtype=torch.bfloat16):
                        prob = torch.sigmoid(model(r_windows[r], q_windows[s]).float())
                    idx = (s[:, None] + torch.arange(L, device="cuda")).flatten()
                    total.index_add_(0, idx, prob.flatten())
                    count.index_add_(0, idx, torch.ones_like(prob).flatten())
                tracks.append(total / count)
            per_channel.append(torch.stack(tracks))
        stacked, combine = torch.stack(per_channel, dim=1), params["ref_combine"]  # (draws, channels, n)
        if mode == "train" and min(train_len, n) < 2 * R:  # _reference_starts fell back to random windows
            combine = params.get("fallback_combine", combine)
        if combine == "mean":
            merged = stacked.mean(dim=0)
        elif combine == "min":
            merged = stacked.min(dim=0).values
        else:
            merged = torch.quantile(stacked, int(combine[1:]) / 100, dim=0)
        return merged[:, :T].cpu().numpy(), min(calibration, T)

    def _channel_tracks(self, model, R, L, K, data, train_len, params):
        """[(k, (channels, T // k) scores)] for each resolution k the series is long enough for, after calibration."""
        T, out = len(data), []
        skip = params.get("split_prefix", False) and params.get("split_short", "cross") == "skip" and 2 * R <= train_len < T
        scales = [k for k in params["scales"] if not (skip and (T - train_len) // k < L)] or [1]
        for k in scales:
            if k > 1 and T // k < L:  # too short to fill one window at this resolution
                continue
            n = (T // k) * k
            how = ["mean"] if k == 1 else {"both": ["mean", "extreme"]}.get(params.get("pool", "mean"), [params.get("pool", "mean")])
            views = [self._score_at(model, R, L, K, self._pool(data[:n], k, h) if k > 1 else data, train_len // k, params)
                     for h in how]
            channels, calibration = np.mean([v[0] for v in views], axis=0, dtype=np.float64), views[0][1]
            if calibration >= 64:  # subtract each channel's alarm level on the anomaly-free prefix
                level = np.quantile(channels[:, :calibration], int(params["calibrate"][1:]) / 100, axis=1)
                channels = np.clip(channels - level[:, None], 0, None)
            out.append((k, channels))
        return out

    @staticmethod
    def _realigned(data, train_len, R, params):
        """The channels at another operating point after the prefix (see align_shift), moved back, and their indices."""
        gate = params.get("align_shift", 0.0)
        if gate <= 0 or not 2 * R <= train_len < len(data):
            return None, []
        before, after = data[:train_len], data[train_len:]
        shift = np.median(after, axis=0) - np.median(before, axis=0)
        which = np.flatnonzero(np.abs(shift) > gate * before.std(axis=0)).tolist()
        if not which:
            return None, []
        moved = data[:, which].copy()
        tail = after[:, which] - np.median(after[:, which], axis=0)
        if params.get("align_gain", False):
            mad = lambda x: np.median(np.abs(x - np.median(x, axis=0)), axis=0)
            a, b = mad(before[:, which]), mad(after[:, which])
            tail = tail * np.where((a > 0) & (b > 0), a / np.where(b > 0, b, 1), 1.0)
        moved[train_len:] = tail + np.median(before[:, which], axis=0)
        return moved, which

    @staticmethod
    def _cross_residuals(data, train_len, R, strength):
        """(T, varying channels) residual of each channel given the others (see cross_views), or None where it does not apply."""
        if strength <= 0 or not 2 * R <= train_len <= len(data):
            return None
        mean, std = data[:train_len].mean(axis=0), data[:train_len].std(axis=0)
        varying = np.flatnonzero(std > 0)
        if len(varying) < 2:
            return None
        z = (data[:, varying] - mean[varying]) / std[varying]
        half = train_len // 2

        def weights(block):  # residual of channel c = (z @ w)[:, c]
            precision = np.linalg.inv(np.cov(block, rowvar=False) + strength * np.eye(block.shape[1]))
            return precision / np.diag(precision)

        first, second = weights(z[:half]), weights(z[half:train_len])
        return np.concatenate([z[:half] @ second, z[half:train_len] @ first, z[train_len:] @ ((first + second) / 2)])

    def score(self, data, train_len, params):
        if params["checkpoint_digest"] not in self._loaded:
            self._loaded[params["checkpoint_digest"]] = self._load(params)
        model, R, L, K = self._loaded[params["checkpoint_digest"]]
        if params.get("min_distinct", 0) > 1:
            keep = [c for c in range(data.shape[1]) if len(np.unique(data[:, c])) >= params["min_distinct"]]
            data = data[:, keep] if keep else data
        if params.get("discrete_below", 0) > 1:
            keep = [c for c in range(data.shape[1]) if len(np.unique(data[:, c])) >= params["discrete_below"]]
            data = data[:, keep] if keep else data
        moved, which = self._realigned(data, train_len, R, params)  # of the measured channels only
        extra = self._cross_residuals(data, train_len, R, params.get("cross_views", 0.0))
        if extra is not None:
            data = np.concatenate([data, extra], axis=1)
        tracks = self._channel_tracks(model, R, L, K, data, train_len, params)
        if which:  # after the first pass, so that without such channels the random draws are those of the entry without it
            for (_, channels), (_, other) in zip(tracks, self._channel_tracks(model, R, L, K, moved, train_len, params)):
                channels[which] = np.minimum(channels[which], other)
        T, per_scale, power = len(data), [], params.get("channel_power", 1)
        for k, channels in tracks:
            coarse = channels.mean(axis=0) if power == 1 else (channels ** power).mean(axis=0) ** (1 / power)
            fine = np.repeat(coarse, k)
            per_scale.append(np.pad(fine, (0, T - len(fine)), mode="edge"))
        stacked = np.stack(per_scale)
        score = stacked.max(axis=0) if params["combine"] == "max" else stacked.mean(axis=0)
        if params.get("trust_prefix", False) and 2 * R <= train_len < T:
            score[:train_len] = score.min()
        return score


DETECTOR = InContext
