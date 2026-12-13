# Architecture

The code answers one question: how well does one pretrained model that compares a window with
normal data from the same series detect anomalies, against detectors that fit each system or score
without a reference? It is built so that every reported number traces back to one cached
computation, and so that the evaluation splits are touched only by runs fixed in advance
([`protocol.md`](protocol.md)).

## Principles

1. **One config holds every tunable value:** `config/default.yaml`. The code holds none.
2. **One override mechanism:** `--set dotted.path=value`, in the CLI, in training, in analyses
   and in every script.
3. **One invocation, one unit of work:** one detector on one split of one track. The loops are
   `scripts/run.py`, which reads what to run from `experiments` in the config.
4. **Two stages, cached by content.** `score` (the expensive detector run) and `evaluate`
   (metrics). Each key hashes exactly the inputs that change the output; a series enters as the hash
   of its file content. A cache entry existing is the only record that work ran.
5. **Detectors are named instances.** A row of a table is an entry under `detectors:`. A new
   setting is a new entry, not a new file.
6. **Every number has one source.** Analyses read the metric cache and write
   `results/analysis/<name>.json`. Tables and figures only lay those files out.

## Layout

```
config/default.yaml   resources, detectors, run, prior, corpus, model, train, metrics, study
tsad/
  cli.py              entry point: score -> evaluate; --set; cache keys
  cache.py            content-addressed score and metric caches
  data.py             series loading in TSB-AD's layout (prefix length from the file name)
  detector.py         the Detector interface and discovery from tsad/baselines, tsad/detectors
  metrics.py          TSB-AD's get_metrics
  model.py            the in-context transformer
  train.py            training on the prior, step or wall-clock budget, distillation
  synth/prior.py      the synthetic prior: generating process, interventions, annotation model
  synth/corpus.py     real unlabelled series with injected anomalies (optional second source)
  detectors/          ours: icad.py (the model on a full series), average.py (mean of entries)
  baselines/          one file per comparison: tsb_ad.py (any TSB-AD method), channelwise.py,
                      multires.py, one-line baselines
  analysis/           one module per analysis; _cells.py loads per-series metrics, stats.py the
                      bootstrap and tests, _output.py the output convention
  paper/              tables.py, figures.py, style.py: the paper's tables and figures from results/
scripts/
  run.py              runs experiments (cells, then their analyses) and training recipes
  make_*.py           build the non-TSB-AD tracks in TSB-AD's layout
  fetch_time_rcd_multi.py
  maintenance/        check_analyses.py (stored numbers come back unchanged),
                      check_coverage.py (experiments produce what the analyses read)
data/lists/           versioned file lists (the spare split, mTSBench)
results/analysis/     <name>.json + <name>.md for every analysis (versioned)
formal/               Lean 4 formalisation of the theory appendix
cache/                scores/, metrics/, train/ (git-ignored; expensive, back it up)
third_party/TSB-AD    TSB-AD at the pinned commit (git-ignored)
```

## Stages

| Stage | Runs | Cache key | Artifact |
|---|---|---|---|
| `score` | the detector on one series (CPU workers, or one at a time on the GPU) | detector module, resolved params (incl. checkpoint path), series content hash, region, seed | `cache/scores/<k[:2]>/<k>.npz`: score and run info (seconds, peak GPU memory, device) |
| `evaluate` | TSB-AD metrics on the cached score | score key, `metrics`, TSB-AD commit, the track's fixed VUS window if any | `cache/metrics/<k[:2]>/<k>.json` |

`evaluate` never runs a detector. It fails for a series with no cached score. A detector's
`resolve()` decides which parameters enter the key. For example, `tsb_ad` merges TSB-AD's
published hyperparameters into it, and `average` includes its members' resolved parameters.

Training is separate: `tsad.train` writes `cache/train/<name>/` and refuses to reuse a name with
another configuration. A detector entry points at the checkpoint by path.

## Our detector

`tsad/detectors/icad.py` applies the model to a full series:

1. Leave out constant, two-valued and (optionally) few-level channels.
2. At each resolution in `scales`, pool blocks (mean and extreme) and cut the series into
   overlapping query windows.
3. Score each window against `n_refs` reference windows drawn from the anomaly-free prefix. Combine
   the draws per point (`min`, or a percentile where the prefix is too short and references are random).
4. Average overlapping windows. Per channel, subtract its alarm level on the prefix (`calibrate`).
5. Combine channels by a power mean (`channel_power`), upsample, and combine resolutions; the
   prefix then gets the series' lowest score (`trust_prefix`).
6. Optionally apply the join-aware rules: no query window across the end of the prefix
   (`split_prefix`, `split_short`), and operating-point alignment (`align_shift`, `align_gain`).

The model (`tsad/model.py`) scales every window by the references' statistics, embeds patches of
both as tokens with a segment embedding, and reads them in one encoder. It returns one logit per
query point.

## Outputs

Each analysis is a `compute(config) -> dict` and a `render(dict)`, saved by
`tsad/analysis/_output.save(name, results, render)`:

- `results/analysis/<name>.json`: `{"meta": {analysis, command, commit, dirty, date, study},
  "results": ...}` at full precision. Proportions stay fractions, estimates are
  `{est, lo, hi, se}`, and keys use config ids.
- `results/analysis/<name>.md`: the report, rendered from the JSON as written, so it cannot show a
  number the JSON lacks.

`tsad/paper/tables.py` and `figures.py` read only these files (`_output.load(name)`). They write
`paper/tables/**.tex`, `paper/figures/*.pdf` and previews in `results/previews/`.
`scripts/maintenance/check_analyses.py` reruns every cache-only analysis from its recorded command
and compares the results with the stored JSON. `scripts/maintenance/check_coverage.py` records the
cache entries each analysis reads and checks that the cells of `experiments` produce all of them,
and that the cells list no series that is not already cached.
