<div align="center">

# Normal Is Relative

### Time-Series Anomaly Detection as In-Context Comparison

**Quy-Anh Dang** · **Chris Ngo**<br>
Knovel Engineering Lab, Singapore

[![arXiv](https://img.shields.io/badge/arXiv-XXXX.XXXXX-b31b1b?logo=arxiv&logoColor=white)](https://arxiv.org/abs/XXXX.XXXXX)
[![Project page](https://img.shields.io/badge/Project-page-1f6feb?logo=googlechrome&logoColor=white)](https://knoveleng.github.io/icad/)
[![Models](https://img.shields.io/badge/Models-ICAD-ffd21e?logo=huggingface&logoColor=black)](https://huggingface.co/knoveleng/ICAD)
[![Datasets](https://img.shields.io/badge/Datasets-5_tracks-ffd21e?logo=huggingface&logoColor=black)](https://huggingface.co/collections/knoveleng/icad-6b1e8a7e7650e01af263c882)
<br>
[![License: MIT](https://img.shields.io/badge/License-MIT-green)](LICENSE)
[![Python 3.11](https://img.shields.io/badge/Python-3.11-3776ab?logo=python&logoColor=white)](pyproject.toml)
[![Lean 4](https://img.shields.io/badge/Proofs-Lean_4-6f42c1)](formal/)

</div>

<p align="center">
  <img src="docs/assets/icad_comparison.gif" width="720"
       alt="Animation: the same query is normal next to its own reference and anomalous next to a reference from another process">
  <br><sub>Outputs of the trained model on samples of its synthetic prior, replayed.</sub>
</p>

Whether a stretch of a time series is anomalous depends on what is normal for the system that
produced it. **ICAD** (*In-Context Anomaly Detector*) poses detection as a comparison: a
2.7M-parameter transformer reads a query window next to a reference window of normal data from the
same series and returns, for each point, the probability that it would be labelled anomalous. It is
trained once, in 0.37 GPU-hours, on synthetic series from a prior that models both anomalies and how
benchmarks label them. No per-system fitting is needed.

With one configuration frozen before evaluation, ICAD has the highest mean VUS-PR on four of five
tracks of three public benchmarks (TSB-AD-U, TSB-AD-M, TAB-U, TAB-M, mTSBench). Where the normal
data come from a separate recording and the tests are short, two inference rules that need no
retraining (**ICAD-J**) remove the drop; on PATH, a dataset not used during development, they raise
VUS-PR from 0.463 to 0.632.

| Paper name | Config id | What it is |
|---|---|---|
| ICAD | `f2_avg` | mean of four models (three seeds of one prior, one intermittent-activity prior); the frozen headline |
| ICAD-1 | `f2_s0` | one of those models |
| ICAD-D | `f2_dist_half` | one model distilled from the four |
| ICAD-J | `f8_avg` | ICAD with the join-aware rules (prefix and later data scored apart, operating-point alignment) |

## Results

Mean VUS-PR over series, with one configuration frozen before evaluation (the paper's main table).

| | TSB-AD-U | TSB-AD-M | mTSBench | TAB-U | TAB-M |
|---|:-:|:-:|:-:|:-:|:-:|
| Best other entry | 0.678 | 0.539 | 0.423 | 0.571 | **0.526** |
| ICAD-1 | 0.694 | 0.582 | 0.490 | 0.707 | 0.377 |
| **ICAD** | **0.718** | **0.598** | **0.508** | **0.718** | 0.361 |
| ICAD-J (post-hoc) | 0.722 | 0.602 | 0.522 | 0.719 | 0.506 |

The best other entries are CHARM (TSB-AD), AxonAD (mTSBench, TAB-M) and Syntropic (TAB-U).

## Released models and data

| | Hugging Face | Contents |
|---|---|---|
| 🤗 Model | [`knoveleng/ICAD`](https://huggingface.co/knoveleng/ICAD) | the four models of ICAD (ICAD-1 is `p9c`) |
| 🤗 Model | [`knoveleng/ICAD-D`](https://huggingface.co/knoveleng/ICAD-D) | one model distilled from the four |
| 🤗 Dataset | [`knoveleng/path-tsad`](https://huggingface.co/datasets/knoveleng/path-tsad) | PATH powertrain, held-out tracks PA and PB |
| 🤗 Dataset | [`knoveleng/care-to-compare-tsad`](https://huggingface.co/datasets/knoveleng/care-to-compare-tsad) | CARE to Compare wind turbines, held-out track CW |
| 🤗 Dataset | [`knoveleng/metropt-tsad`](https://huggingface.co/datasets/knoveleng/metropt-tsad) | MetroPT compressor failures, case study MP |
| 🤗 Dataset | [`knoveleng/hai-tsad`](https://huggingface.co/datasets/knoveleng/hai-tsad) | HAI testbed, development track HM |
| 🤗 Dataset | [`knoveleng/tep-tsad`](https://huggingface.co/datasets/knoveleng/tep-tsad) | Tennessee Eastman, development track TE |

```bash
hf download knoveleng/ICAD --local-dir cache/train            # the checkpoints, where the code expects them
```

## Install

```bash
git clone https://github.com/TheDatumOrg/TSB-AD.git third_party/TSB-AD
git -C third_party/TSB-AD checkout 303dffbfc11612995b17b06633f8c9d0ea0e38e5
uv venv --python 3.11 .venv && uv pip install --python .venv/bin/python -e .
```

A 24 GB GPU is enough for training and for our detector. Metrics, analyses, tables and
figures run on the CPU. Then unpack TSB-AD-U and TSB-AD-M into `data/sources/`
([TSB-AD-U.zip](https://www.thedatum.org/datasets/TSB-AD-U.zip),
[TSB-AD-M.zip](https://www.thedatum.org/datasets/TSB-AD-M.zip)). The other benchmarks are listed in
[`docs/usage.md`](docs/usage.md#data).

## Train the model

```bash
python scripts/run.py train p9c p9c_s1 p9c_s2 p12a   # the four members of ICAD
python scripts/run.py train p16b                     # ICAD-D, distilled from those four
python scripts/run.py train                          # every training run the paper reports, ablations included
```

Each run is a recipe in `recipes:` of [`config/default.yaml`](config/default.yaml): overrides of the
prior, model and training settings, 64,000 steps for the models above. A run is written under
`cache/train/<name>/`, and a finished run is skipped. `python scripts/run.py train --check` compares
every recipe with the configuration its run recorded.

## Score one detector

```bash
python -m tsad.cli run --set run.detector=f2_avg --set run.track=U --set run.split=tuning
python -m tsad.analysis.leaderboard --set run.track=U --set run.split=tuning
```

`run` is `score` (the detector on every series of the split, cached per series), then `evaluate`
(TSB-AD's metrics, from cached scores only). A detector is an entry under `detectors:` in
[`config/default.yaml`](config/default.yaml): ours, the TSB-AD methods and the foundation-model
baselines. `--set dotted.path=value` changes any setting for one run. Re-running a finished point
does nothing.

## Run the experiments

```bash
python scripts/run.py --list          # every experiment, its cells and how much of each is cached
python scripts/run.py frozen_eval     # ICAD and ICAD-1 on the TSB-AD evaluation splits, then the analyses
python scripts/run.py all --check     # cache only: what is missing, without running anything
```

An experiment is a named list of cells (detectors × tracks × splits) under `experiments:` in the
config, one per run of [`docs/protocol.md`](docs/protocol.md): `frozen_eval`, `mtsbench`,
`heldout_tab`, `ablation_eval`, `distilled_eval`, `boundary_posthoc` (ICAD-J), `heldout_path`,
`heldout_real` and the development runs. The runner scores what is missing, reports every failed
series, then refreshes the analyses that report the experiment.

Every reported number is in `results/analysis/<name>.json`, with a readable `.md` next to it. The
paper's tables and figures are generated from those files alone (`python -m tsad.paper.tables`,
`python -m tsad.paper.figures`; the main figure needs Inkscape). `python -m tsad.paper.site` then refreshes the
project page in `docs/` (its data and figures) from the same files.

## Documentation

- [`docs/usage.md`](docs/usage.md): data, training, scoring, the experiment scripts, analyses and
  the paper's tables and figures.
- [`docs/configuration.md`](docs/configuration.md): every config block, the detector parameters,
  and what each change re-runs.
- [`docs/architecture.md`](docs/architecture.md): layout, stages, cache and outputs.
- [`docs/extending.md`](docs/extending.md): adding a baseline, a model variant, a track or an
  analysis.
- [`docs/protocol.md`](docs/protocol.md): which entries were frozen before which run, and which
  results are post-hoc.
- [`formal/`](formal/): the Lean 4 formalisation of the paper's theory appendix.

## Citation

```bibtex
@misc{normalisrelative2026,
  title         = {Normal Is Relative: Time-Series Anomaly Detection as In-Context Comparison},
  author        = {Quy-Anh Dang and Chris Ngo},
  year          = {2026},
  eprint        = {XXXX.XXXXX},
  archivePrefix = {arXiv},
  primaryClass  = {cs.LG},
  url           = {https://arxiv.org/abs/XXXX.XXXXX},
}
```
