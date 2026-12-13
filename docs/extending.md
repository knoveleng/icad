# Extending

| To add | Do |
|---|---|
| a parameter setting of an existing detector | one entry under `detectors:` |
| a TSB-AD method | one entry with `name: tsb_ad` and `params: {model: <TSB-AD name>, hp: {}}` |
| a new baseline | one file in `tsad/baselines/` exposing `DETECTOR`, plus an entry |
| a trained variant of our model | a `tsad.train` run with `--set` overrides, plus an `icad` entry pointing at its checkpoint |
| an average of entries | one entry with `name: average` and `params: {members: [...]}` |
| a track | a builder script, an entry in `resources.tracks`, a file list |
| a row in the leaderboards | the entry id in `study.cells.<track>` (and a name in `study.names`) |
| a run of several cells | an entry under `experiments:`, run by `python scripts/run.py <name>` |
| a training run to reproduce | an entry under `recipes:`, trained by `python scripts/run.py train <name>` |
| an analysis | one module in `tsad/analysis/` with `compute()` and `render()` |
| a paper table or figure | a function in `tsad/paper/tables.py` or `figures.py` reading a result file |

## A baseline

```python
# tsad/baselines/my_detector.py
import numpy as np
from ..detector import Detector

class MyDetector(Detector):
    PARAM_SCHEMA = {"window": int}            # every key of `params` must be listed, with its type

    def score(self, data, train_len, params):  # data: (T, C); train_len: anomaly-free prefix length
        return np.abs(data - data[:max(train_len, 1)].mean(0)).mean(1)   # (T,) higher = more anomalous

DETECTOR = MyDetector
```

```yaml
detectors:
  my_w64: {name: my_detector, params: {window: 64}}
```

```bash
python -m tsad.cli run --set run.detector=my_w64 --set run.track=U --set run.split=tuning
```

`build()` checks the entry against `PARAM_SCHEMA` (missing, extra and mistyped keys fail before
any series runs). Override `resolve(params, track, config)` when a parameter stands for values
defined elsewhere, e.g. a library's defaults. The resolved dict is what enters the cache key. To
add a parameter after results are cached, list it in `OPTIONAL` with its default, and drop it in
`resolve()` when it equals the default so existing keys stay valid. Set `gpu: true` on the entry for
a GPU detector.

## A variant of our model

Train it under a new name, then point an entry at the checkpoint:

```bash
python -m tsad.train --set train.name=my_prior --set train.budget_steps=64000 \
  --set prior.p_label_margin=1.0 --set prior.label_margin_range=[1,129] --set prior.p_steps=0.15
```

```yaml
detectors:
  my_prior_s0: {name: icad, gpu: true, params: {checkpoint: cache/train/my_prior/ckpt.pt, reference: train, n_refs: 16,
                ref_combine: min, stride: 256, batch_size: 512, scales: [1, 2, 4, 8, 16, 32], combine: mean, pool: both,
                fallback_combine: q25, min_distinct: 3, trust_prefix: true, calibrate: q95, channel_power: 2}}
```

A new prior component is a new key in `prior` and its use in `tsad/synth/prior.py`. Set its default
so that it is off, which leaves earlier runs unchanged. A new inference option in
`tsad/detectors/icad.py` follows the `OPTIONAL` rule above.

## A track

1. Write `scripts/make_<name>.py`. It writes one CSV per series to `data/sources/<NAME>-TSB/` in
   TSB-AD's layout (channel columns, then `Label`; the prefix length as `_tr_<n>_` in the file name)
   and a list `data/lists/<NAME>.csv` with a `file_name` column. Keep the build settings in
   `resources.<name>`.
2. Add `resources.tracks.<ID>: {data_dir: ..., file_lists: {eval: ...}}`. Add `univariate: true` to
   use TSB-AD's univariate hyperparameters, and `sliding_window: N` to fix the VUS window.
3. Run detectors with `run.region=holdout` when the prefix is a separate training recording.

## An analysis

```python
# tsad/analysis/my_analysis.py
import argparse
from .. import cli
from . import _cells, _output

def compute(config) -> dict:
    ...   # read per-series metrics through _cells; intervals through stats
    return {"unit": "VUS-PR (fraction)", "n": ..., "rows": ...}

def render(r):
    print("# My analysis\n")
    ...

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--set", dest="overrides", action="append", default=[])
    config = cli.load_config(overrides=parser.parse_args().overrides)
    _output.save("my_analysis", compute(config), render, fenced=False)

if __name__ == "__main__":
    main()
```

Keep its settings in `study.my_analysis`. An analysis reads the cache only. If it must run a model,
add it to `study.check.skip` so that `check_analyses.py` leaves it out.
