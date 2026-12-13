# Usage

All commands run from the repository root with the environment of the README's install step
(`.venv/bin/python`, or `python` with the environment activated).

## Data

Every track is a directory of CSV files in TSB-AD's layout (channel columns, then `Label`; the
length of the anomaly-free prefix is the `_tr_<n>_` field of the file name) plus a file list in
`data/lists/`. Raw downloads go to `data/sources/`, which is not versioned.

| Track | Paper name | Source, kept in | Build |
|---|---|---|---|
| `U`, `M` | TSB-AD-U, TSB-AD-M | [TSB-AD-U.zip](https://www.thedatum.org/datasets/TSB-AD-U.zip), [TSB-AD-M.zip](https://www.thedatum.org/datasets/TSB-AD-M.zip) → `data/sources/` | none |
| `B` | mTSBench | [hf.co/datasets/PLAN-Lab/mTSBench](https://huggingface.co/datasets/PLAN-Lab/mTSBench) → `data/sources/mTSBench/`; the authors' result matrix (`Selectors/Orthus/perfor_matrix_test/performance_matrix_vus_pr.csv` of [PLAN-Lab/mTSBench](https://github.com/PLAN-Lab/mTSBench)) → `data/sources/mTSBench-published/` | `scripts/make_mtsbench.py` |
| `TU`, `TM` | TAB-U, TAB-M | `TAB_dataset.zip` of [TAB](https://github.com/decisionintelligence/TAB) → `data/sources/TAB/` | `scripts/make_tab.py` |
| `PA`, `PB` | PATH | `normal.parquet`, `anomalous.parquet` of the Hugging Face mirror `lcs-crr/PATH` → `data/sources/PATH/` | `scripts/make_path.py` |
| `CW` | CARE to Compare | version 6, doi:10.5281/zenodo.15846963 → `data/sources/CARE/` | `scripts/make_care.py` |
| `MP` | MetroPT | MetroPT-3 (UCI 791) and MetroPT2 (doi:10.5281/zenodo.7766691) → `data/sources/MetroPT/` | `scripts/make_metropt.py` |
| `HM` | HAI (development) | versions 20.07, 21.03, 22.04, 23.05 of [icsdataset/hai](https://github.com/icsdataset/hai) → `data/sources/HAI/` | `scripts/make_hai.py` |
| `TE` | TEP (development) | Rieth et al., doi:10.7910/DVN/6C3JR1 → `data/sources/TEP/` | `scripts/make_tep.py` |
| `SU`, `SM` | shifted tracks (development) | TSB-AD tuning series | `scripts/make_shifted.py` |

The univariate spare split (`data/lists/TSB-AD-U-Spare.csv`, written by
`scripts/make_spare_list.py`) is versioned. So is the mTSBench list.

Baselines that need a one-off step:

- `time_rcd_m` (Time-RCD's multivariate checkpoint) reads a converted copy written by
  `python scripts/fetch_time_rcd_multi.py`, which renames the keys TSB-AD's port expects. At TSB-AD's
  window size it fits a 24 GB GPU only for series with few channels.
- `python -m tsad.synth.corpus` builds the real-series corpus (UTSD) used only by pilot 4.

## Train

```bash
python -m tsad.train --set train.name=my_run --set train.budget_steps=64000 \
  --set prior.p_label_margin=1.0 --set prior.label_margin_range=[1,129] --set prior.p_outliers=0.15
```

Training samples are generated on the fly by CPU workers from the synthetic prior (`prior`), so no
sample is seen twice. The run directory `cache/train/<name>/` holds `run_config.json` (the fully
resolved config), `log.jsonl`, and at the end `ckpt.pt` and `final.json` (cost and prior
validation). A name is bound to
one configuration: reusing it with other `prior`, `model` or `train` settings is an error.

- `train.budget_steps` fixes the number of steps. Without it, `train.budget_minutes` caps wall-clock
  time. Use steps whenever the GPU is shared, so that runs stay comparable.
- `train.distill.teachers=[p9c,p9c_s1,p9c_s2,p12a]` trains towards the teachers' mean probability,
  mixed with the labels by `train.distill.weight`.

The paper's training runs are recipes under `recipes:` in the config. `scripts/run.py train` trains
every recipe that has no checkpoint yet, or only the named ones:

```bash
python scripts/run.py train p9c p9c_s1 p9c_s2 p12a
python scripts/run.py train --check     # each recipe against the run_config.json of its finished run
```

| Run | Used by | Recipe |
|---|---|---|
| `p9c` | ICAD, ICAD-1 | label margins 1–128 points, frequent outliers; 64,000 steps |
| `p9c_s1`, `p9c_s2` | ICAD | as `p9c`, seeds 1 and 2 |
| `p12a` | ICAD | as `p9c`, plus intermittent activity |
| `p16b`, `p16d` | ICAD-D | as `p12a`, half teachers (the four above) and half labels; seeds 3 and 4 |
| `p16a`, `p16c` | ablation | as `p16b` with teachers only; without teachers |
| `p1_base`, `p18_base` | ablation | the base prior, 20 minutes and 64,000 steps |
| `p7a` | ablation | label margins only, 20 minutes |
| `p15a` | ablation | as `p12a`, 14M-parameter model |
| `p17a`, `p17b`, `p17c` | development | queries at another operating point; a self-scaled query view |

## Score and evaluate

One invocation runs one detector on one split of one track:

```bash
python -m tsad.cli run      --set run.detector=f2_s0 --set run.track=U --set run.split=tuning
python -m tsad.cli score    ...    # the detector only; scores cached per series
python -m tsad.cli evaluate ...    # metrics from cached scores only; never runs a detector
python -m tsad.cli show-config --set ...   # the resolved configuration
```

| Setting | Values |
|---|---|
| `run.detector` | any id under `detectors:` in the config |
| `run.track` | `U`, `M`, `B`, `TU`, `TM`, `PA`, `PB`, `CW`, `MP`, `HM`, `TE`, `SU`, `SM` |
| `run.split` | `tuning`, `eval`, `spare` (U only) on TSB-AD; `eval` on held-out tracks; `dev` on development tracks |
| `run.region` | `full` (TSB-AD), `holdout` (detector sees prefix + test, metrics on the test; mTSBench and the held-out tracks), `test` (test part only) |
| `run.limit` | the first N series, for smoke tests |
| `run.workers` | parallel series for CPU detectors; GPU detectors (`gpu: true`) run one series at a time |

A series that fails is reported and leaves no cache entry; the rest of the run continues and the
command exits with status 1. Memory-heavy baselines (PCA and Sub-PCA on long or wide series) should
run with `run.workers` of 1–2. A worker that dies is retried alone, so only the series that killed it
fails.

## Experiments

`scripts/run.py` holds the loops over `tsad.cli run`. An experiment is a named list of cell groups under
`experiments:` in the config. Each group is every listed detector on every split of every track at
one region:

```yaml
heldout_path:
  note: "2026-12-02, the one run on PATH (PA, PB), baselines first, then the frozen pipeline and the fixed entries"
  cells:
    - {tracks: [PA, PB], splits: [eval], region: holdout, detectors: [const, random, ..., f8_s0, f8_avg]}
    - {tracks: [PA, PB], splits: [eval], region: test, detectors: [time_rcd_m]}
  analyses: [heldout --study path]
```

```bash
python scripts/run.py --list                  # every experiment, its cells and how much of each is cached
python scripts/run.py heldout_path            # score what is missing, then the analyses
python scripts/run.py heldout_path --check    # cache only: report missing series, run nothing (exit 1 if any)
python scripts/run.py all                     # every experiment, in order
python scripts/run.py mtsbench --only f2_s0   # a subset of the detectors
python scripts/run.py frozen_eval --no-analyses --set run.limit=2   # a smoke test
```

A failed series is reported and the run continues, and the command exits with status 1 if any series
or analysis failed. A detector whose checkpoint is missing is reported as untrained and skipped. How
cells run comes from `runner:` in the config: workers per track and per detector, memory limits
(`limits`: the first N series), and the Python environment of the foundation-model baselines
(`environments.fm`: TimesFM, Chronos and MOMENT need a second environment with `timesfm<2`,
`momentfm` and `autogluon.timeseries`). `--retries N` reruns a cell while series fail; Chronos per
channel needs it, because AutoGluon leaks file handles.

| Experiment | Runs | Reported by |
|---|---|---|
| `development` | baselines, the frozen entries, their ablations and the distilled students on the tuning and spare splits | `leaderboard`, `ablation` |
| `frozen_eval` | ICAD (`f2_avg`), ICAD-1 (`f2_s0`) and the baselines on the TSB-AD evaluation splits | `leaderboard`, `published` |
| `mtsbench` | protocol checks (constant score, PCA as published), our frozen entries, baselines mTSBench lacks | `mtsbench` |
| `ablation_eval` | one change per entry against ICAD-1; averages of two and three models | `ablation`, `training` |
| `pipeline_baselines` | baselines inside our pipeline's model-independent steps | `pipeline` |
| `few_level_filter` | `f3` (few-level channel filter) | `published`, `ablation`, `mtsbench` |
| `distilled_eval` | ICAD-D on the evaluation splits and mTSBench | `published`, `ablation`, `mtsbench` |
| `heldout_tab` | baselines, then our fixed entries on TAB-U and TAB-M | `heldout` |
| `alignment_dev`, `alignment_tm` | operating-point alignment (`f4`) and pilot 17 on the shifted tracks; `f4` once on TAB-M | `shifted`, `heldout` |
| `boundary_dev` | the join-aware rules on HAI, TEP, the shifted tracks and the tuning splits | `hai`, `hai --study tep`, `shifted` |
| `boundary_posthoc` | ICAD-J (`f8_avg`, `f8_s0`) on every held-out and evaluation track | `remedy`, `heldout`, `mtsbench`, `published` |
| `heldout_path` | PATH (`PA`, `PB`) | `heldout --study path` |
| `heldout_real` | MetroPT (`MP`) and CARE to Compare (`CW`) | `heldout --study metropt`, `--study care` |

[`protocol.md`](protocol.md) says which of these runs were fixed in advance and which are post-hoc.
`python scripts/maintenance/check_coverage.py` checks that the experiments produce every cached
entry the stored analyses read. The development leaderboards (`study.check.development`) also show
the training pilots, whose checkpoints are not released; no experiment reproduces those rows.

## Analyses

An analysis reads the metric cache only, never runs a detector, and writes
`results/analysis/<name>.{json,md}`:

```bash
python -m tsad.analysis.leaderboard --set run.track=U --set run.split=eval   # leaderboard_U_eval
python -m tsad.analysis.published   --set run.track=U   # ours against every published per-series table
python -m tsad.analysis.mtsbench                        # ours against mTSBench's 24 published detectors
python -m tsad.analysis.heldout [--study path|care|metropt]
python -m tsad.analysis.ablation    --set run.track=U
python -m tsad.analysis.breakdown   --set run.track=U --set run.split=tuning
python -m tsad.analysis.evalmix     # evaluation-mix estimate from the tuning and spare splits only
python -m tsad.analysis.shifted | hai [--study tep] | remedy | pipeline | training
```

The `.json` holds full-precision numbers and provenance (`meta`: command, commit, date). The `.md`
is rendered from the written JSON, so it cannot show a number the JSON lacks. Each JSON's
`meta.command` is the command that regenerates it.

Two analyses run the model on the CPU instead of reading the cache: `tsad.analysis.join` (normal-point
score against time since the join, on HAI) and `tsad.analysis.examples` (the method figure's
comparisons).

After any change to `tsad/analysis`, check that every stored number comes back unchanged:

```bash
python scripts/maintenance/check_analyses.py          # compare, then restore the stored files
python scripts/maintenance/check_analyses.py --keep   # keep the regenerated files
```

## Paper tables and figures

```bash
python -m tsad.paper.tables     # -> paper/tables/<section>/<name>.tex
python -m tsad.paper.figures    # -> paper/figures/<name>.pdf, results/previews/<name>.{png,json}
```

Both read `results/analysis/*.json` only: no cache, no GPU. Display names come from
`study.paper.names`, and no value is typed in either script.
