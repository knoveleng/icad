# Evaluation protocol

Which entries were fixed before which run, and which results are post-hoc. The paper reports every
post-hoc entry next to the frozen headline, never instead of it.

## Splits

- **Development:** the TSB-AD tuning splits (48 univariate, 20 multivariate series) and the
  univariate spare split (`run.split=spare`). The spare split holds the 472 curated TSB-AD-U series in
  neither the tuning nor the evaluation list (UCR 152, YAHOO 224, WSD 86, Stock 10). It is outside
  TSB-AD's protocol, so anything chosen with it is reported as such. The 48 tuning series alone
  cannot separate variants: training seeds differ by about 0.02 on their mean.
- **Evaluation:** the TSB-AD evaluation lists, mTSBench, and the held-out tracks. Our model is never
  run on them until its configuration is frozen.
- **Development tracks made after the benchmarks were seen:** the shifted tracks `SU`, `SM`, HAI
  (`HM`) and TEP (`TE`). Nothing on them is a held-out result.

The evaluation lists repeat series. By values, the 350 univariate evaluation series are 334 distinct
ones not in the tuning list, and the 180 multivariate ones are 161. Results are reported on both
sets. A few evaluation files are byte-identical to tuning files (2 univariate, 10 multivariate). The
content-addressed cache therefore shows development pilots with 2 series on the evaluation
leaderboard; those rows are not evaluation results.

The 20 multivariate tuning series are easier than the evaluation series of the same datasets, so a
multivariate tuning mean is not an estimate of the evaluation mean. `tsad.analysis.evalmix`
estimates the univariate evaluation mean from the development splits alone. For published baselines
it lands within about 0.01 of their actual mean.

## Timeline

Each run is an experiment in the config (`python scripts/run.py <experiment>`); the scripts that made
them are kept outside the release.

| Date | Experiment | Entries | Status |
|---|---|---|---|
| 2026-11-28 | `frozen_eval`: TSB-AD evaluation splits | ICAD (`f2_avg`, headline), ICAD-1 (`f2_s0`) | frozen beforehand on tuning and spare |
| 2026-11-29 | `mtsbench`: mTSBench | `f2_avg`, `f2_s0`, unchanged | frozen; nothing developed on mTSBench |
| 2026-11-29 | `few_level_filter` | `f3_*`: `f2` plus `discrete_below: 32` (few-level channel filter), developed on the multivariate tuning split | post-evaluation variant |
| 2026-11-29 | `distilled_eval` | ICAD-D (`f2_dist_half`) and its second seed, fixed on tuning and spare | post-evaluation variant |
| 2026-11-30 | `heldout_tab`: TAB-U, TAB-M | `f2_avg`, `f2_s0`, ICAD-D and, on TAB-M, the `f3` counterparts, fixed before the run | held-out; nothing changed afterwards |
| 2026-11-30 | `alignment_tm`: TAB-M | `f4_*`: operating-point alignment, developed on `SU`/`SM` in response to SKAB | post-hoc |
| 2026-12-01 | `boundary_posthoc`: TAB-U, TAB-M, TSB-AD evaluation, mTSBench | ICAD-J (`f8_avg`, `f8_s0`): the join-aware rules, fixed on HAI and the shifted and tuning splits | post-hoc |
| 2026-12-02 | `heldout_path`: PATH (`PA`, `PB`) | `f8_avg` (the claim rests on it, on `PA`), `f8_s0`, the frozen pipeline, baselines | held-out; fixed before the run |
| 2026-12-04 | `heldout_real`: CARE (`CW`), MetroPT (`MP`) | `f8_avg` (the claim, on `CW`), `f8_s0`, the frozen pipeline, baselines | held-out; fixed before the run |

Each held-out track was run once and is reported whatever the outcome. The tracks, entries,
baselines and settings were fixed before the run, and nothing was developed on the track afterwards.
`MP` has too few series for a test of significance and is reported per failure.

Development entries that never touched an evaluation or held-out track: pilot 17 (in `alignment_dev`,
a prior with queries at another operating point and a self-scaled query view) and the cross-channel
residual views (`x*_s0`, `f9_s0`).

## Metrics and baselines

- Metrics come from TSB-AD's reference implementation, and the headline is VUS-PR. F1-family values
  are oracle maxima over thresholds. Point-adjusted F1 is used for no decision.
- The published TSB-AD bar is read from every file in
  `third_party/TSB-AD/benchmark_exp/leaderboard_results/`. Some files name the score column after
  the method instead of `VUS-PR` (CHARM, AxonAD, StreamVAE). A reader that expects one column name
  would silently skip the strongest entries.
- mTSBench is track `B` with `run.region=holdout`: the detector sees the train split, then the test
  split, and metrics are on the test split with the benchmark's fixed VUS window of 100. Published
  detectors that need no training are rerun on the test split alone (`run.region=test`). This is how
  `const` and `pca_default` reproduce the published numbers. Baselines the benchmark lacks are run
  by us (`study.mtsbench.reruns`). The per-channel wrappers (`*_cw`) are our adaptation of univariate
  methods, not entries their authors published for multivariate data.
- On the held-out tracks, baselines are run by us with TSB-AD's published hyperparameters. A
  baseline that runs out of memory on prefix + test is run on the test alone and marked in
  `study.<name>.regions`. CHARM is a hosted API and is not among them.
- Memory-heavy baselines (PCA and Sub-PCA on long or wide series) run with `run.workers` of 1–2 and
  not next to a training run.
