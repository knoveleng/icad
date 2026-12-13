# Configuration

`config/default.yaml` is the only config file. Every tunable value lives there, and the code holds
none. To change a value for one invocation, use `--set dotted.path=value`. The value is parsed as
YAML, so `0.25`, `true`, `[1, 2]` and `{a: 1}` become numbers, booleans, lists and maps:

```bash
python -m tsad.cli run --set run.detector=f2_s0 --set run.track=M --set run.workers=2
python -m tsad.cli show-config --set run.track=B     # print the resolved configuration
```

The same flag works for `tsad.train`, every `tsad.analysis.*` module and every script. Scripts pass
it through to `tsad.cli`.

## Blocks

| Block | Holds | Read by |
|---|---|---|
| `resources` | facts the code cannot derive: the pinned TSB-AD commit, each track's data directory and file lists, how each `make_*.py` builds its track, published tables | everything |
| `detectors` | named detector instances: the rows of every table | `tsad.cli` |
| `run` | the one unit of work: detector, track, split, region, workers, seed | `tsad.cli` |
| `prior` | the synthetic prior that generates training samples | `tsad.train` |
| `corpus` | the optional real-series corpus (UTSD) with injected anomalies | `tsad.train`, `tsad.synth.corpus` |
| `model` | the transformer: patch, width, depth, heads | `tsad.train` |
| `train` | one training run: name, budget, optimiser, distillation | `tsad.train` |
| `metrics` | TSB-AD metric settings and the metrics computed | `tsad.cli evaluate` |
| `runner` | how a cell runs: workers, memory limits, the Python environment of each detector | `scripts/run.py` |
| `recipes` | the paper's training runs: run name -> overrides of `prior`, `model`, `train` | `scripts/run.py train` |
| `experiments` | what was run: named lists of cells, and the analyses that report them | `scripts/run.py` |
| `study` | every analysis setting: cells, splits, baselines, names | `tsad.analysis.*`, `tsad.paper.*` |

## What re-runs what

| Change | Re-runs |
|---|---|
| a new detector entry, or a parameter of one | `score` for that entry only, then `evaluate` |
| a metric setting (`metrics.*`) | `evaluate` only |
| an analysis setting (`study.*`) | nothing; analyses read the metric cache |
| a `prior`, `corpus`, `model` or `train` setting | a new training run (a new `train.name`), then `score` for the detector entry that points at its checkpoint |
| `run.region`, `run.seed` | `score` and `evaluate` |
| `run.workers`, `run.limit`, `run.threads_per_worker`, anything in `runner` | nothing already cached |
| `experiments`, `recipes` | nothing already cached; `scripts/run.py` runs only what is missing |

A series enters a cache key as the hash of its file content, never its path. So a series that
appears in two lists, or under two names, is scored once.

## `run`

| Key | Default | Meaning |
|---|---|---|
| `detector` | `var96` | an id from `detectors` |
| `track` | `U` | a key of `resources.tracks` (see [`usage.md`](usage.md#data)) |
| `split` | `tuning` | a key of that track's `file_lists` |
| `region` | `full` | `full`: the detector sees and is scored on the whole series (TSB-AD). `holdout`: it sees the whole series, metrics on the part after the prefix (mTSBench, held-out tracks). `test`: only the part after the prefix |
| `limit` | `null` | first N series only |
| `workers` | 8 | parallel series for CPU detectors |
| `threads_per_worker` | 2 | BLAS/OpenMP threads per worker |
| `seed` | 2024 | TSB-AD's seed, set before every series |

## `detectors`

Each entry is `{name: <module>, params: {...}}`, plus `gpu: true` for detectors that run series one
at a time in the main process and record peak GPU memory. `name` is a module in `tsad/baselines/`
or `tsad/detectors/`. A new setting of an existing detector is a new entry here, not a new file.

| Module | Params | Used for |
|---|---|---|
| `icad` | see below | our detector |
| `average` | `members`: list of entry ids | ICAD (`f2_avg`), ICAD-J (`f8_avg`) and other averages |
| `tsb_ad` | `model`: a TSB-AD model name; `hp`: overrides of its published hyperparameters (`{}` = as published) | PCA, Sub-PCA, KShapeAD, POLY, SR, AxonAD, TSPulse, Time-RCD, Syntropic, TimesFM, Chronos, MOMENT, ... |
| `channelwise` | `member`: an entry id run on each channel, scores averaged | `*_cw` baselines on multivariate data |
| `multires` | `member`, `scales`, `trust_prefix`, `min_len` | a baseline inside our pipeline's model-independent steps |
| `random_score`, `constant`, `moving_variance`, `squared_diff` | | floors and one-line baselines |

### `icad` parameters

The frozen single model, ICAD-1 (`f2_s0`):

```yaml
f2_s0: {name: icad, gpu: true, params: {checkpoint: cache/train/p9c/ckpt.pt, reference: train, n_refs: 16,
        ref_combine: min, stride: 256, batch_size: 512, scales: [1, 2, 4, 8, 16, 32], combine: mean, pool: both,
        fallback_combine: q25, min_distinct: 3, trust_prefix: true, calibrate: q95, channel_power: 2}}
```

| Param | Meaning |
|---|---|
| `checkpoint` | a `ckpt.pt` written by `tsad.train` |
| `reference` | where reference windows come from: `train` (uniform draws from the anomaly-free prefix, falling back to `random` where the prefix is shorter than two windows), `prefix`, `previous`, `random`, `mixed` |
| `n_refs` | number of reference draws (`random`, `mixed`, `train`) |
| `ref_combine` | how draws merge per point: `mean`, `min` (normal if any reference explains it), or `qNN` (a percentile over draws) |
| `fallback_combine` | replaces `ref_combine` where `train` falls back to random windows |
| `stride`, `batch_size` | query-window stride and inference batch |
| `scales`, `combine`, `pool` | downsampling factors (must include 1), how resolutions are combined (`mean`, `max`), and how a block becomes one point (`mean`, `extreme`, `both`) |
| `min_distinct` | leave out channels with fewer distinct values (3: constant and two-valued channels) |
| `discrete_below` | then leave out few-level channels below this many values, unless none would remain (`f3`) |
| `trust_prefix` | give the prefix the series' lowest score where it holds two reference windows |
| `calibrate` | `qNN`: subtract each channel's alarm level on the prefix (that percentile of its prefix scores) |
| `channel_power` | combine channels by a power mean (1: mean; 2: root mean square) |
| `ref_select` | `random` (default) or `nearest` reference windows |
| `align_shift`, `align_gain` | operating-point alignment: a channel whose data after the prefix lies more than `align_shift` prefix standard deviations from it is scored again moved back onto the prefix (and rescaled, with `align_gain`); each point keeps the lower score |
| `split_prefix`, `split_short` | join-aware tiling: no query window crosses the end of the prefix; `split_short: skip` leaves out resolutions at which the data after the prefix is shorter than one window |
| `cross_views` | ridge strength of cross-channel residual views, scored as further channels (0 = off) |

The parameters added later (`OPTIONAL` in `tsad/detectors/icad.py`) may be left out. A value equal
to its default is dropped before keying, so older cache entries stay valid.

ICAD-J (`f8_*`) is `f2_*` plus `align_shift: 3.0, align_gain: true, split_prefix: true,
split_short: skip`.

## `prior`, `model`, `train`

`prior` holds every probability and range of the generator in `tsad/synth/prior.py`, with a comment on
each key in the config. It has three parts: the generating process (seasonality, trend, noise, AR,
random walk, steps, intermittent activity), the interventions (anomaly counts, kinds and sizes) and
the annotation model (`p_label_margin`, `label_margin_range`, `p_regime`), which describes how an
anomaly becomes labels. The paper's prior is the default plus `p_label_margin: 1.0`,
`label_margin_range: [1, 129]` and `p_outliers: 0.15`. The intermittent-activity member adds
`p_gate: 0.15` and `gate_dwell_range: [10, 150]`.

`model` defaults are the 2.7M-parameter model: `patch: 8`, `d_model: 192`, `n_layers: 6`,
`n_heads: 6`, `d_ff: 768`. `use_reference: false` is the ablation that never sees the reference.

`train`: `name` (the run directory `cache/train/<name>/`), `budget_minutes` or `budget_steps`,
`batch_size`, `lr`, `weight_decay`, `warmup_steps`, `grad_clip`, `data_workers`, `seed`, and
`distill: {teachers, weight}`.

## `runner`, `recipes`, `experiments`

```yaml
runner:
  workers: 2                     # parallel series for CPU detectors
  track_workers: {U: 4, TU: 3}
  detector_workers: {pca: 1}
  limits: {pca: {TM: 46}}        # first N series only (PCA on PUMP needs more memory)
  environments:
    fm: {python: .venv-fm/bin/python, detectors: [timesfm, chronos, ...], variables: {HF_HUB_OFFLINE: 1}}
recipes:
  p9c: {prior.p_label_margin: 1.0, prior.label_margin_range: "[1,129]", prior.p_outliers: 0.15, train.budget_steps: 64000}
experiments:
  frozen_eval:
    note: "2026-11-28, the one evaluation run of the frozen entries"
    cells:
      - {tracks: [U, M], splits: [eval], detectors: [f2_s0, f2_avg]}       # region defaults to full
    analyses: [leaderboard --set run.track=U --set run.split=eval, ...]
```

A recipe's keys are `--set` paths, and `train.name` is the recipe's name. An experiment lists what was
run, which can be less than an analysis reports on: an analysis reads every entry in its `study`
block and shows those that have results. `limits` decides which series a cell covers, so it is part
of what a reported mean averages over.

## `metrics`

```yaml
metrics:
  vus: {version: opt, thre: 250}
  include: [VUS-PR, AUC-PR, VUS-ROC, AUC-ROC, Standard-F1, PA-F1, Event-based-F1]
```

Metrics come from TSB-AD's reference implementation, and the headline is VUS-PR. The VUS window is
TSB-AD's ACF-based estimate per series, unless the track fixes one (`sliding_window: 100` on
mTSBench). F1-family values are oracle maxima over thresholds. Point-adjusted F1 is computed for
completeness and used for no decision.

## `study`

One sub-block per analysis, named after its module (`ablation`, `published`, `mtsbench`,
`heldout`, `path`, `care`, `metropt`, `hai`, `tep`, `shifted`, `remedy`, `pipeline`, `evalmix`,
`breakdown`, `join`, `examples`, `training`). Each holds that analysis's cells, splits, baselines and
margins, with a comment in the config. Shared keys:

| Key | Meaning |
|---|---|
| `cells.<track>` | the rows of the leaderboards |
| `headline` | `VUS-PR` |
| `columns` | metrics shown in leaderboards (within `metrics.include`) |
| `bootstrap` | `{n: 2000, seed: 0}` for every interval |
| `rank_min_coverage` | entries covering less than this fraction of a split get no average rank |
| `names` | long display names in analysis reports |
| `paper.names` | short display names in the paper's tables and figures (`f2_avg: ICAD`, ...) |
| `check.skip` | analyses that run the model and are left out of `check_analyses.py` |
