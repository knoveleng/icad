<!-- Rendered from care.json; regenerate, do not edit. -->

# Held-out CARE to Compare wind-turbine events: the fixed entries against the frozen pipeline and baselines run by us

Mean VUS-PR on the points after the prefix. Every detector reads 20,000 normal-status records of the turbine's training year and then the test: two more weeks of normal-status records followed by the prediction frame up to the end of the labelled event. Track, entries and baselines were fixed before this one run; nothing was developed on CARE. Series are grouped by wind farm. A method covers fewer series where it failed.

## Track CW: 45 series (C 27, A 12, B 6)

| Method | Series | Mean over series | 95% CI | Mean over datasets | Clean prefix (45) | C | A | B |
|---|---|---|---|---|---|---|---|---|
| AxonAD (trained per series on the prefix, TSB-AD hyperparameters) | 45 | 0.694 | 0.631–0.760 | 0.678 | 0.694 | 0.755 | 0.532 | 0.747 |
| Syntropic (prefix statistics + Time-RCD, per channel, mean over channels; reads the train split) | 45 | 0.685 | 0.616–0.757 | 0.673 | 0.685 | 0.747 | 0.503 | 0.769 |
| **Post-hoc variant: mean of four models, prefix and later data scored apart + alignment** | 45 | 0.645 | 0.580–0.712 | 0.652 | 0.645 | 0.667 | 0.545 | 0.744 |
| CNN (trained per series on the prefix, TSB-AD hyperparameters) | 45 | 0.637 | 0.580–0.698 | 0.627 | 0.637 | 0.702 | 0.439 | 0.741 |
| **Post-hoc variant: single model, prefix and later data scored apart + alignment** | 45 | 0.635 | 0.575–0.701 | 0.647 | 0.635 | 0.659 | 0.519 | 0.763 |
| Ours, single model (seed 0), frozen inference + prefix calibration + RMS over channels | 45 | 0.633 | 0.560–0.715 | 0.622 | 0.633 | 0.682 | 0.500 | 0.683 |
| LSTMAD (trained per series on the prefix, TSB-AD hyperparameters) | 45 | 0.631 | 0.573–0.696 | 0.623 | 0.631 | 0.696 | 0.432 | 0.741 |
| Ours, mean of four models, frozen inference + prefix calibration + RMS over channels | 45 | 0.629 | 0.554–0.710 | 0.613 | 0.629 | 0.684 | 0.482 | 0.672 |
| OmniAnomaly (trained per series on the prefix, TSB-AD hyperparameters) | 45 | 0.611 | 0.555–0.672 | 0.610 | 0.611 | 0.656 | 0.456 | 0.719 |
| Moving variance (96) | 45 | 0.591 | 0.539–0.645 | 0.597 | 0.591 | 0.635 | 0.415 | 0.742 |
| PCA | 18 | 0.568 | 0.477–0.659 | 0.608 | 0.568 |  | 0.490 | 0.726 |
| Time-RCD (zero-shot, univariate checkpoint per channel, mean over channels) | 45 | 0.509 | 0.436–0.586 | 0.561 | 0.509 | 0.467 | 0.498 | 0.719 |
| Squared difference | 45 | 0.466 | 0.410–0.526 | 0.514 | 0.466 | 0.445 | 0.393 | 0.702 |
| Random score | 45 | 0.454 | 0.398–0.516 | 0.506 | 0.454 | 0.428 | 0.391 | 0.699 |
| Constant score | 45 | 0.451 | 0.395–0.514 | 0.503 | 0.451 | 0.426 | 0.387 | 0.697 |
| Time-RCD (zero-shot, multivariate checkpoint) | 10 | 0.353 | 0.255–0.481 | 0.353 | 0.353 |  | 0.353 |  |

### Cost on track CW

Detector run only, on this machine (one 24 GB GPU); for methods trained per series the time includes that training. CPU methods ran several series in parallel (workers), so their times are per series under that load.

| Method | Mean s per series | Points per s | Peak GPU MB | Parallel workers |
|---|---|---|---|---|
| AxonAD (trained per series on the prefix, TSB-AD hyperparameters) | 54.82 | 451 | 272 | 1 |
| Syntropic (prefix statistics + Time-RCD, per channel, mean over channels; reads the train split) | 169.34 | 146 | 575 | 1 |
| Post-hoc variant: mean of four models, prefix and later data scored apart + alignment | 128.56 | 192 | 1053 | 1 |
| CNN (trained per series on the prefix, TSB-AD hyperparameters) | 7.04 | 3512 | 32 | 1 |
| Post-hoc variant: single model, prefix and later data scored apart + alignment | 32.66 | 757 | 1022 | 1 |
| Ours, single model (seed 0), frozen inference + prefix calibration + RMS over channels | 56.25 | 439 | 1022 | 1 |
| LSTMAD (trained per series on the prefix, TSB-AD hyperparameters) | 21.16 | 1168 | 169 | 1 |
| Ours, mean of four models, frozen inference + prefix calibration + RMS over channels | 222.14 | 111 | 1053 | 1 |
| OmniAnomaly (trained per series on the prefix, TSB-AD hyperparameters) | 70.06 | 353 | 158 | 1 |
| Moving variance (96) | 0.09 | 289471 |  | 2 |
| PCA | 79.78 | 315 |  | 1 |
| Time-RCD (zero-shot, univariate checkpoint per channel, mean over channels) | 80.78 | 306 | 575 | 1 |
| Squared difference | 0.04 | 637850 |  | 2 |
| Random score | 0.00 | 65761937 |  | 2 |
| Constant score | 0.00 | 1317553446 |  | 2 |
| Time-RCD (zero-shot, multivariate checkpoint) | 0.75 | 4551 | 17279 | 1 |

### Post-hoc variant: mean of four models, prefix and later data scored apart + alignment: paired differences on track CW

Ours minus the baseline per series; wins and losses beyond 0.01.

| Against | Series | Difference | 95% CI | p | Wins / losses |
|---|---|---|---|---|---|
| AxonAD (trained per series on the prefix, TSB-AD hyperparameters) | 45 | -0.050 | -0.095 to -0.004 | 0.0301 | 14 / 29 |
| Syntropic (prefix statistics + Time-RCD, per channel, mean over channels; reads the train split) | 45 | -0.040 | -0.099 to +0.016 | 0.3075 | 22 / 22 |
| CNN (trained per series on the prefix, TSB-AD hyperparameters) | 45 | +0.007 | -0.027 to +0.046 | 0.7628 | 23 / 22 |
| Ours, single model (seed 0), frozen inference + prefix calibration + RMS over channels | 45 | +0.011 | -0.029 to +0.059 | 1.0000 | 18 / 18 |
| LSTMAD (trained per series on the prefix, TSB-AD hyperparameters) | 45 | +0.013 | -0.021 to +0.050 | 0.7205 | 26 / 18 |
| Ours, mean of four models, frozen inference + prefix calibration + RMS over channels | 45 | +0.016 | -0.023 to +0.064 | 0.6147 | 19 / 16 |
| OmniAnomaly (trained per series on the prefix, TSB-AD hyperparameters) | 45 | +0.033 | +0.003 to +0.064 | 0.0152 | 29 / 16 |
| PCA | 18 | +0.043 | +0.007 to +0.083 | 0.0483 | 11 / 5 |
| Moving variance (96) | 45 | +0.054 | -0.005 to +0.114 | 0.0821 | 26 / 17 |
| Time-RCD (zero-shot, multivariate checkpoint) | 10 | +0.133 | +0.041 to +0.227 | 0.0273 | 8 / 2 |
| Time-RCD (zero-shot, univariate checkpoint per channel, mean over channels) | 45 | +0.136 | +0.085 to +0.193 | 0.0000 | 33 / 9 |
| Squared difference | 45 | +0.179 | +0.120 to +0.241 | 0.0000 | 33 / 9 |
| Random score | 45 | +0.191 | +0.133 to +0.250 | 0.0000 | 37 / 7 |
| Constant score | 45 | +0.193 | +0.135 to +0.253 | 0.0000 | 38 / 7 |

### Post-hoc variant: single model, prefix and later data scored apart + alignment: paired differences on track CW

Ours minus the baseline per series; wins and losses beyond 0.01.

| Against | Series | Difference | 95% CI | p | Wins / losses |
|---|---|---|---|---|---|
| AxonAD (trained per series on the prefix, TSB-AD hyperparameters) | 45 | -0.059 | -0.103 to -0.017 | 0.0167 | 16 / 28 |
| Syntropic (prefix statistics + Time-RCD, per channel, mean over channels; reads the train split) | 45 | -0.050 | -0.109 to +0.006 | 0.2618 | 20 / 21 |
| CNN (trained per series on the prefix, TSB-AD hyperparameters) | 45 | -0.002 | -0.036 to +0.032 | 0.7543 | 20 / 20 |
| Ours, single model (seed 0), frozen inference + prefix calibration + RMS over channels | 45 | +0.002 | -0.036 to +0.042 | 0.9822 | 19 / 22 |
| LSTMAD (trained per series on the prefix, TSB-AD hyperparameters) | 45 | +0.004 | -0.029 to +0.036 | 0.9199 | 23 / 19 |
| Ours, mean of four models, frozen inference + prefix calibration + RMS over channels | 45 | +0.007 | -0.033 to +0.047 | 0.4331 | 24 / 18 |
| OmniAnomaly (trained per series on the prefix, TSB-AD hyperparameters) | 45 | +0.024 | -0.007 to +0.053 | 0.0638 | 26 / 13 |
| PCA | 18 | +0.032 | -0.012 to +0.077 | 0.1815 | 9 / 7 |
| Moving variance (96) | 45 | +0.045 | -0.010 to +0.099 | 0.1070 | 24 / 17 |
| Time-RCD (zero-shot, multivariate checkpoint) | 10 | +0.116 | -0.001 to +0.219 | 0.1055 | 8 / 2 |
| Time-RCD (zero-shot, univariate checkpoint per channel, mean over channels) | 45 | +0.126 | +0.075 to +0.182 | 0.0000 | 30 / 11 |
| Squared difference | 45 | +0.170 | +0.114 to +0.230 | 0.0000 | 34 / 9 |
| Random score | 45 | +0.181 | +0.128 to +0.238 | 0.0000 | 37 / 7 |
| Constant score | 45 | +0.184 | +0.130 to +0.240 | 0.0000 | 37 / 7 |

