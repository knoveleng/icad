<!-- Rendered from metropt.json; regenerate, do not edit. -->

# Case study on the MetroPT metro-train compressor failures: the fixed entries against the frozen pipeline and baselines run by us

Mean VUS-PR on the points after the prefix. Every detector reads the 20,000 records before the test and then the test, which runs from 48 hours before a reported failure to its end. Six series (grouped by dataset: M3 is MetroPT-3, M2 is MetroPT2) are too few for a test of significance; read the per-series values. Fixed before this one run; nothing was developed on MetroPT.

## Track MP: 6 series (M3 4, M2 2)

| Method | Series | Mean over series | 95% CI | Mean over datasets | Clean prefix (6) | M3 | M2 |
|---|---|---|---|---|---|---|---|
| **Post-hoc variant: single model, prefix and later data scored apart + alignment** | 6 | 0.834 | 0.666–0.971 | 0.874 | 0.834 | 0.755 | 0.994 |
| Ours, single model (seed 0), frozen inference + prefix calibration + RMS over channels | 6 | 0.832 | 0.663–0.970 | 0.871 | 0.832 | 0.756 | 0.985 |
| PCA | 6 | 0.823 | 0.651–0.963 | 0.850 | 0.823 | 0.769 | 0.931 |
| **Post-hoc variant: mean of four models, prefix and later data scored apart + alignment** | 6 | 0.803 | 0.640–0.943 | 0.851 | 0.803 | 0.707 | 0.995 |
| CNN (trained per series on the prefix, TSB-AD hyperparameters) | 6 | 0.798 | 0.633–0.928 | 0.834 | 0.798 | 0.725 | 0.944 |
| Ours, mean of four models, frozen inference + prefix calibration + RMS over channels | 6 | 0.785 | 0.621–0.932 | 0.837 | 0.785 | 0.680 | 0.994 |
| OmniAnomaly (trained per series on the prefix, TSB-AD hyperparameters) | 6 | 0.767 | 0.682–0.845 | 0.788 | 0.767 | 0.725 | 0.851 |
| LSTMAD (trained per series on the prefix, TSB-AD hyperparameters) | 6 | 0.740 | 0.636–0.846 | 0.761 | 0.740 | 0.698 | 0.824 |
| AxonAD (trained per series on the prefix, TSB-AD hyperparameters) | 6 | 0.733 | 0.510–0.932 | 0.795 | 0.733 | 0.609 | 0.982 |
| Syntropic (prefix statistics + Time-RCD, per channel, mean over channels; reads the train split) | 6 | 0.685 | 0.455–0.904 | 0.739 | 0.685 | 0.575 | 0.903 |
| Squared difference | 6 | 0.422 | 0.226–0.641 | 0.443 | 0.422 | 0.381 | 0.506 |
| Time-RCD (zero-shot, multivariate checkpoint) | 1 | 0.370 | 0.370–0.370 | 0.370 | 0.370 | 0.370 |  |
| Time-RCD (zero-shot, univariate checkpoint per channel, mean over channels) | 6 | 0.338 | 0.222–0.475 | 0.376 | 0.338 | 0.262 | 0.489 |
| Random score | 6 | 0.305 | 0.155–0.469 | 0.315 | 0.305 | 0.285 | 0.345 |
| Constant score | 6 | 0.304 | 0.154–0.468 | 0.314 | 0.304 | 0.284 | 0.343 |
| Moving variance (96) | 6 | 0.301 | 0.127–0.503 | 0.342 | 0.301 | 0.218 | 0.466 |

### Cost on track MP

Detector run only, on this machine (one 24 GB GPU); for methods trained per series the time includes that training. CPU methods ran several series in parallel (workers), so their times are per series under that load.

| Method | Mean s per series | Points per s | Peak GPU MB | Parallel workers |
|---|---|---|---|---|
| Post-hoc variant: single model, prefix and later data scored apart + alignment | 4.13 | 10593 | 270 | 1 |
| Ours, single model (seed 0), frozen inference + prefix calibration + RMS over channels | 3.80 | 11510 | 270 | 1 |
| PCA | 8.82 | 4957 |  | 1 |
| Post-hoc variant: mean of four models, prefix and later data scored apart + alignment | 16.41 | 2665 | 301 | 1 |
| CNN (trained per series on the prefix, TSB-AD hyperparameters) | 5.66 | 7721 | 21 | 1 |
| Ours, mean of four models, frozen inference + prefix calibration + RMS over channels | 15.29 | 2860 | 301 | 1 |
| OmniAnomaly (trained per series on the prefix, TSB-AD hyperparameters) | 68.62 | 637 | 126 | 1 |
| LSTMAD (trained per series on the prefix, TSB-AD hyperparameters) | 5.24 | 8338 | 75 | 1 |
| AxonAD (trained per series on the prefix, TSB-AD hyperparameters) | 20.80 | 2101 | 221 | 1 |
| Syntropic (prefix statistics + Time-RCD, per channel, mean over channels; reads the train split) | 67.88 | 644 | 575 | 1 |
| Squared difference | 0.00 | 9394357 |  | 2 |
| Time-RCD (zero-shot, multivariate checkpoint) | 0.91 | 15114 | 15552 | 1 |
| Time-RCD (zero-shot, univariate checkpoint per channel, mean over channels) | 7.88 | 5551 | 575 | 1 |
| Random score | 0.00 | 209864286 |  | 2 |
| Constant score | 0.00 | 2590171964 |  | 2 |
| Moving variance (96) | 0.01 | 3499481 |  | 2 |

### Post-hoc variant: mean of four models, prefix and later data scored apart + alignment: paired differences on track MP

Ours minus the baseline per series; wins and losses beyond 0.01.

| Against | Series | Difference | 95% CI | p | Wins / losses |
|---|---|---|---|---|---|
| Ours, single model (seed 0), frozen inference + prefix calibration + RMS over channels | 6 | -0.029 | -0.096 to +0.011 | 1.0000 | 2 / 2 |
| PCA | 6 | -0.019 | -0.151 to +0.078 | 0.8438 | 3 / 2 |
| CNN (trained per series on the prefix, TSB-AD hyperparameters) | 6 | +0.005 | -0.034 to +0.038 | 0.8438 | 3 / 3 |
| Ours, mean of four models, frozen inference + prefix calibration + RMS over channels | 6 | +0.019 | +0.003 to +0.037 | 0.2188 | 3 / 0 |
| OmniAnomaly (trained per series on the prefix, TSB-AD hyperparameters) | 6 | +0.036 | -0.086 to +0.145 | 0.6875 | 4 / 2 |
| LSTMAD (trained per series on the prefix, TSB-AD hyperparameters) | 6 | +0.063 | -0.034 to +0.167 | 0.2188 | 5 / 1 |
| AxonAD (trained per series on the prefix, TSB-AD hyperparameters) | 6 | +0.070 | -0.136 to +0.313 | 0.3125 | 4 / 1 |
| Syntropic (prefix statistics + Time-RCD, per channel, mean over channels; reads the train split) | 6 | +0.119 | -0.071 to +0.284 | 0.3125 | 5 / 1 |
| Squared difference | 6 | +0.381 | +0.148 to +0.612 | 0.0625 | 5 / 1 |
| Time-RCD (zero-shot, multivariate checkpoint) | 1 | +0.408 | +0.408 to +0.408 | 1.0000 | 1 / 0 |
| Time-RCD (zero-shot, univariate checkpoint per channel, mean over channels) | 6 | +0.465 | +0.333 to +0.589 | 0.0312 | 6 / 0 |
| Random score | 6 | +0.498 | +0.300 to +0.698 | 0.0312 | 6 / 0 |
| Constant score | 6 | +0.499 | +0.301 to +0.700 | 0.0312 | 6 / 0 |
| Moving variance (96) | 6 | +0.503 | +0.305 to +0.688 | 0.0312 | 6 / 0 |

### Post-hoc variant: single model, prefix and later data scored apart + alignment: paired differences on track MP

Ours minus the baseline per series; wins and losses beyond 0.01.

| Against | Series | Difference | 95% CI | p | Wins / losses |
|---|---|---|---|---|---|
| Ours, single model (seed 0), frozen inference + prefix calibration + RMS over channels | 6 | +0.002 | -0.008 to +0.011 | 0.8438 | 2 / 1 |
| PCA | 6 | +0.012 | -0.138 to +0.151 | 0.8438 | 4 / 2 |
| CNN (trained per series on the prefix, TSB-AD hyperparameters) | 6 | +0.037 | +0.005 to +0.069 | 0.1562 | 4 / 2 |
| Ours, mean of four models, frozen inference + prefix calibration + RMS over channels | 6 | +0.050 | +0.005 to +0.124 | 0.0625 | 3 / 0 |
| OmniAnomaly (trained per series on the prefix, TSB-AD hyperparameters) | 6 | +0.067 | -0.075 to +0.213 | 0.4375 | 4 / 2 |
| LSTMAD (trained per series on the prefix, TSB-AD hyperparameters) | 6 | +0.094 | -0.024 to +0.217 | 0.2188 | 5 / 1 |
| AxonAD (trained per series on the prefix, TSB-AD hyperparameters) | 6 | +0.101 | -0.102 to +0.339 | 0.3125 | 4 / 1 |
| Syntropic (prefix statistics + Time-RCD, per channel, mean over channels; reads the train split) | 6 | +0.150 | -0.063 to +0.371 | 0.3125 | 5 / 1 |
| Squared difference | 6 | +0.412 | +0.161 to +0.664 | 0.0625 | 5 / 1 |
| Time-RCD (zero-shot, univariate checkpoint per channel, mean over channels) | 6 | +0.497 | +0.341 to +0.657 | 0.0312 | 6 / 0 |
| Random score | 6 | +0.529 | +0.316 to +0.747 | 0.0312 | 6 / 0 |
| Constant score | 6 | +0.531 | +0.317 to +0.749 | 0.0312 | 6 / 0 |
| Moving variance (96) | 6 | +0.534 | +0.313 to +0.745 | 0.0312 | 6 / 0 |
| Time-RCD (zero-shot, multivariate checkpoint) | 1 | +0.579 | +0.579 to +0.579 | 1.0000 | 1 / 0 |

