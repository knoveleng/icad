<!-- Rendered from path.json; regenerate, do not edit. -->

# Held-out PATH powertrain sequences: the fixed entries against the frozen pipeline and baselines run by us

Mean VUS-PR on the points after the prefix. Every detector reads the nominal sequences of the prefix and then one test sequence (PA: prefix of the test's drive cycle; PB: one prefix of any cycle). Tracks, entries and baselines were fixed before this one run; nothing was developed on PATH. A method covers fewer series where it failed.

## Track PA: 99 series (brakingregen 33, extwind 33, torquereq 32, pumpspeed 1)

| Method | Series | Mean over series | 95% CI | Mean over datasets | Clean prefix (99) | brakingregen | extwind | torquereq | pumpspeed |
|---|---|---|---|---|---|---|---|---|---|
| **Post-hoc variant: mean of four models, prefix and later data scored apart + alignment** | 99 | 0.632 | 0.590–0.674 | 0.714 | 0.632 | 0.693 | 0.618 | 0.573 | 0.970 |
| Syntropic (prefix statistics + Time-RCD, per channel, mean over channels; reads the train split) | 99 | 0.620 | 0.581–0.659 | 0.665 | 0.620 | 0.682 | 0.627 | 0.544 | 0.809 |
| **Post-hoc variant: single model, prefix and later data scored apart + alignment** | 99 | 0.603 | 0.561–0.646 | 0.680 | 0.603 | 0.671 | 0.550 | 0.576 | 0.921 |
| AxonAD (trained per series on the prefix, TSB-AD hyperparameters) | 99 | 0.600 | 0.555–0.646 | 0.693 | 0.600 | 0.680 | 0.540 | 0.568 | 0.983 |
| Time-RCD (zero-shot, multivariate checkpoint) | 99 | 0.572 | 0.521–0.619 | 0.670 | 0.572 | 0.563 | 0.588 | 0.552 | 0.975 |
| PCA | 99 | 0.567 | 0.521–0.610 | 0.640 | 0.567 | 0.518 | 0.579 | 0.596 | 0.869 |
| Random score | 99 | 0.552 | 0.512–0.593 | 0.629 | 0.552 | 0.581 | 0.523 | 0.541 | 0.870 |
| Constant score | 99 | 0.550 | 0.511–0.592 | 0.631 | 0.550 | 0.580 | 0.522 | 0.538 | 0.885 |
| Squared difference | 99 | 0.549 | 0.509–0.590 | 0.618 | 0.549 | 0.565 | 0.531 | 0.541 | 0.837 |
| OmniAnomaly (trained per series on the prefix, TSB-AD hyperparameters) | 99 | 0.548 | 0.508–0.590 | 0.627 | 0.548 | 0.534 | 0.549 | 0.552 | 0.872 |
| LSTMAD (trained per series on the prefix, TSB-AD hyperparameters) | 99 | 0.548 | 0.507–0.591 | 0.641 | 0.548 | 0.578 | 0.529 | 0.523 | 0.934 |
| Moving variance (96) | 99 | 0.544 | 0.499–0.590 | 0.620 | 0.544 | 0.521 | 0.547 | 0.556 | 0.857 |
| CNN (trained per series on the prefix, TSB-AD hyperparameters) | 99 | 0.541 | 0.501–0.583 | 0.626 | 0.541 | 0.580 | 0.522 | 0.511 | 0.891 |
| Time-RCD (zero-shot, univariate checkpoint per channel, mean over channels) | 99 | 0.505 | 0.460–0.550 | 0.570 | 0.505 | 0.552 | 0.486 | 0.468 | 0.773 |
| Ours, mean of four models, frozen inference + prefix calibration + RMS over channels | 99 | 0.463 | 0.415–0.510 | 0.527 | 0.463 | 0.566 | 0.415 | 0.398 | 0.730 |
| Ours, single model (seed 0), frozen inference + prefix calibration + RMS over channels | 99 | 0.462 | 0.415–0.509 | 0.526 | 0.462 | 0.564 | 0.410 | 0.404 | 0.725 |

### Cost on track PA

Detector run only, on this machine (one 24 GB GPU); for methods trained per series the time includes that training. CPU methods ran several series in parallel (workers), so their times are per series under that load.

| Method | Mean s per series | Points per s | Peak GPU MB | Parallel workers |
|---|---|---|---|---|
| Post-hoc variant: mean of four models, prefix and later data scored apart + alignment | 8.40 | 2792 | 177 | 1 |
| Syntropic (prefix statistics + Time-RCD, per channel, mean over channels; reads the train split) | 8.54 | 2746 | 575 | 1 |
| Post-hoc variant: single model, prefix and later data scored apart + alignment | 2.13 | 11012 | 146 | 1 |
| AxonAD (trained per series on the prefix, TSB-AD hyperparameters) | 27.98 | 838 | 221 | 1 |
| Time-RCD (zero-shot, multivariate checkpoint) | 0.21 | 11615 | 2467 | 1 |
| PCA | 5.69 | 4118 |  | 1 |
| Random score | 0.00 | 136845678 |  | 2 |
| Constant score | 0.00 | 2170829008 |  | 2 |
| Squared difference | 0.00 | 11299899 |  | 2 |
| OmniAnomaly (trained per series on the prefix, TSB-AD hyperparameters) | 79.79 | 294 | 126 | 1 |
| LSTMAD (trained per series on the prefix, TSB-AD hyperparameters) | 12.36 | 1896 | 75 | 1 |
| Moving variance (96) | 0.01 | 3625301 |  | 2 |
| CNN (trained per series on the prefix, TSB-AD hyperparameters) | 5.40 | 4341 | 21 | 1 |
| Time-RCD (zero-shot, univariate checkpoint per channel, mean over channels) | 8.00 | 2932 | 575 | 1 |
| Ours, mean of four models, frozen inference + prefix calibration + RMS over channels | 22.08 | 1062 | 177 | 1 |
| Ours, single model (seed 0), frozen inference + prefix calibration + RMS over channels | 5.96 | 3934 | 146 | 1 |

### Post-hoc variant: mean of four models, prefix and later data scored apart + alignment: paired differences on track PA

Ours minus the baseline per series; wins and losses beyond 0.01.

| Against | Series | Difference | 95% CI | p | Wins / losses |
|---|---|---|---|---|---|
| Syntropic (prefix statistics + Time-RCD, per channel, mean over channels; reads the train split) | 99 | +0.012 | -0.022 to +0.045 | 0.3267 | 52 / 44 |
| AxonAD (trained per series on the prefix, TSB-AD hyperparameters) | 99 | +0.032 | -0.001 to +0.065 | 0.1061 | 54 / 40 |
| Time-RCD (zero-shot, multivariate checkpoint) | 99 | +0.060 | +0.027 to +0.093 | 0.0009 | 61 / 32 |
| PCA | 99 | +0.065 | +0.031 to +0.099 | 0.0002 | 69 / 29 |
| Random score | 99 | +0.081 | +0.060 to +0.103 | 0.0000 | 67 / 25 |
| Constant score | 99 | +0.082 | +0.061 to +0.104 | 0.0000 | 68 / 28 |
| Squared difference | 99 | +0.084 | +0.059 to +0.112 | 0.0000 | 65 / 27 |
| OmniAnomaly (trained per series on the prefix, TSB-AD hyperparameters) | 99 | +0.084 | +0.055 to +0.113 | 0.0000 | 68 / 25 |
| LSTMAD (trained per series on the prefix, TSB-AD hyperparameters) | 99 | +0.085 | +0.059 to +0.112 | 0.0000 | 67 / 22 |
| Moving variance (96) | 99 | +0.088 | +0.055 to +0.122 | 0.0000 | 72 / 24 |
| CNN (trained per series on the prefix, TSB-AD hyperparameters) | 99 | +0.091 | +0.069 to +0.116 | 0.0000 | 72 / 21 |
| Time-RCD (zero-shot, univariate checkpoint per channel, mean over channels) | 99 | +0.127 | +0.093 to +0.160 | 0.0000 | 79 / 16 |
| Ours, mean of four models, frozen inference + prefix calibration + RMS over channels | 99 | +0.169 | +0.140 to +0.198 | 0.0000 | 88 / 10 |
| Ours, single model (seed 0), frozen inference + prefix calibration + RMS over channels | 99 | +0.170 | +0.142 to +0.198 | 0.0000 | 87 / 9 |

### Post-hoc variant: single model, prefix and later data scored apart + alignment: paired differences on track PA

Ours minus the baseline per series; wins and losses beyond 0.01.

| Against | Series | Difference | 95% CI | p | Wins / losses |
|---|---|---|---|---|---|
| Syntropic (prefix statistics + Time-RCD, per channel, mean over channels; reads the train split) | 99 | -0.017 | -0.051 to +0.015 | 0.4873 | 45 / 46 |
| AxonAD (trained per series on the prefix, TSB-AD hyperparameters) | 99 | +0.003 | -0.026 to +0.032 | 0.9416 | 47 / 48 |
| Time-RCD (zero-shot, multivariate checkpoint) | 99 | +0.031 | -0.005 to +0.065 | 0.0739 | 53 / 40 |
| PCA | 99 | +0.036 | +0.002 to +0.071 | 0.0398 | 55 / 38 |
| Random score | 99 | +0.051 | +0.037 to +0.067 | 0.0000 | 63 / 27 |
| Constant score | 99 | +0.052 | +0.038 to +0.068 | 0.0000 | 63 / 27 |
| Squared difference | 99 | +0.054 | +0.033 to +0.076 | 0.0000 | 58 / 30 |
| OmniAnomaly (trained per series on the prefix, TSB-AD hyperparameters) | 99 | +0.054 | +0.029 to +0.080 | 0.0004 | 60 / 34 |
| LSTMAD (trained per series on the prefix, TSB-AD hyperparameters) | 99 | +0.055 | +0.033 to +0.078 | 0.0000 | 62 / 27 |
| Moving variance (96) | 99 | +0.059 | +0.031 to +0.088 | 0.0001 | 68 / 28 |
| CNN (trained per series on the prefix, TSB-AD hyperparameters) | 99 | +0.061 | +0.043 to +0.082 | 0.0000 | 68 / 26 |
| Time-RCD (zero-shot, univariate checkpoint per channel, mean over channels) | 99 | +0.098 | +0.066 to +0.129 | 0.0000 | 74 / 20 |
| Ours, mean of four models, frozen inference + prefix calibration + RMS over channels | 99 | +0.140 | +0.112 to +0.167 | 0.0000 | 86 / 11 |
| Ours, single model (seed 0), frozen inference + prefix calibration + RMS over channels | 99 | +0.140 | +0.115 to +0.166 | 0.0000 | 87 / 11 |

## Track PB: 99 series (brakingregen 33, extwind 33, torquereq 32, pumpspeed 1)

| Method | Series | Mean over series | 95% CI | Mean over datasets | Clean prefix (99) | brakingregen | extwind | torquereq | pumpspeed |
|---|---|---|---|---|---|---|---|---|---|
| Time-RCD (zero-shot, univariate checkpoint per channel, mean over channels) | 99 | 0.652 | 0.600–0.701 | 0.698 | 0.652 | 0.671 | 0.660 | 0.619 | 0.841 |
| **Post-hoc variant: mean of four models, prefix and later data scored apart + alignment** | 99 | 0.610 | 0.564–0.654 | 0.691 | 0.610 | 0.646 | 0.584 | 0.588 | 0.946 |
| PCA | 99 | 0.601 | 0.554–0.647 | 0.658 | 0.601 | 0.552 | 0.626 | 0.617 | 0.836 |
| AxonAD (trained per series on the prefix, TSB-AD hyperparameters) | 99 | 0.597 | 0.552–0.643 | 0.677 | 0.597 | 0.651 | 0.569 | 0.560 | 0.928 |
| **Post-hoc variant: single model, prefix and later data scored apart + alignment** | 99 | 0.590 | 0.549–0.630 | 0.667 | 0.590 | 0.622 | 0.558 | 0.580 | 0.910 |
| Syntropic (prefix statistics + Time-RCD, per channel, mean over channels; reads the train split) | 99 | 0.575 | 0.530–0.621 | 0.678 | 0.575 | 0.597 | 0.604 | 0.510 | 1.000 |
| Time-RCD (zero-shot, multivariate checkpoint) | 99 | 0.572 | 0.521–0.619 | 0.670 | 0.572 | 0.563 | 0.588 | 0.552 | 0.975 |
| OmniAnomaly (trained per series on the prefix, TSB-AD hyperparameters) | 99 | 0.569 | 0.528–0.612 | 0.641 | 0.569 | 0.560 | 0.573 | 0.567 | 0.864 |
| LSTMAD (trained per series on the prefix, TSB-AD hyperparameters) | 99 | 0.564 | 0.523–0.607 | 0.637 | 0.564 | 0.576 | 0.553 | 0.554 | 0.863 |
| Random score | 99 | 0.552 | 0.513–0.593 | 0.635 | 0.552 | 0.585 | 0.522 | 0.540 | 0.893 |
| Constant score | 99 | 0.550 | 0.511–0.592 | 0.631 | 0.550 | 0.580 | 0.522 | 0.538 | 0.885 |
| Squared difference | 99 | 0.548 | 0.508–0.590 | 0.618 | 0.548 | 0.564 | 0.531 | 0.541 | 0.838 |
| CNN (trained per series on the prefix, TSB-AD hyperparameters) | 99 | 0.547 | 0.503–0.591 | 0.628 | 0.547 | 0.570 | 0.528 | 0.532 | 0.881 |
| Moving variance (96) | 99 | 0.545 | 0.500–0.590 | 0.613 | 0.545 | 0.519 | 0.549 | 0.559 | 0.826 |
| Ours, single model (seed 0), frozen inference + prefix calibration + RMS over channels | 99 | 0.496 | 0.446–0.548 | 0.551 | 0.496 | 0.540 | 0.473 | 0.468 | 0.724 |
| Ours, mean of four models, frozen inference + prefix calibration + RMS over channels | 99 | 0.493 | 0.443–0.546 | 0.553 | 0.493 | 0.530 | 0.477 | 0.464 | 0.738 |

### Cost on track PB

Detector run only, on this machine (one 24 GB GPU); for methods trained per series the time includes that training. CPU methods ran several series in parallel (workers), so their times are per series under that load.

| Method | Mean s per series | Points per s | Peak GPU MB | Parallel workers |
|---|---|---|---|---|
| Time-RCD (zero-shot, univariate checkpoint per channel, mean over channels) | 8.59 | 2931 | 575 | 1 |
| Post-hoc variant: mean of four models, prefix and later data scored apart + alignment | 8.39 | 3000 | 175 | 1 |
| PCA | 6.06 | 4153 |  | 1 |
| AxonAD (trained per series on the prefix, TSB-AD hyperparameters) | 36.64 | 687 | 221 | 1 |
| Post-hoc variant: single model, prefix and later data scored apart + alignment | 2.13 | 11842 | 144 | 1 |
| Syntropic (prefix statistics + Time-RCD, per channel, mean over channels; reads the train split) | 8.62 | 2919 | 575 | 1 |
| Time-RCD (zero-shot, multivariate checkpoint) | 0.21 | 11672 | 2467 | 1 |
| OmniAnomaly (trained per series on the prefix, TSB-AD hyperparameters) | 88.60 | 284 | 126 | 1 |
| LSTMAD (trained per series on the prefix, TSB-AD hyperparameters) | 7.86 | 3201 | 75 | 1 |
| Random score | 0.00 | 155573600 |  | 2 |
| Constant score | 0.00 | 2291650709 |  | 2 |
| Squared difference | 0.00 | 10713582 |  | 2 |
| CNN (trained per series on the prefix, TSB-AD hyperparameters) | 4.97 | 5065 | 21 | 1 |
| Moving variance (96) | 0.01 | 3601741 |  | 2 |
| Ours, single model (seed 0), frozen inference + prefix calibration + RMS over channels | 5.48 | 4592 | 145 | 1 |
| Ours, mean of four models, frozen inference + prefix calibration + RMS over channels | 22.02 | 1143 | 176 | 1 |

### Post-hoc variant: mean of four models, prefix and later data scored apart + alignment: paired differences on track PB

Ours minus the baseline per series; wins and losses beyond 0.01.

| Against | Series | Difference | 95% CI | p | Wins / losses |
|---|---|---|---|---|---|
| Time-RCD (zero-shot, univariate checkpoint per channel, mean over channels) | 99 | -0.042 | -0.081 to -0.008 | 0.0388 | 38 / 55 |
| PCA | 99 | +0.009 | -0.026 to +0.044 | 0.5005 | 49 / 45 |
| AxonAD (trained per series on the prefix, TSB-AD hyperparameters) | 99 | +0.013 | -0.019 to +0.043 | 0.7218 | 48 / 44 |
| Syntropic (prefix statistics + Time-RCD, per channel, mean over channels; reads the train split) | 99 | +0.034 | +0.000 to +0.067 | 0.0506 | 55 / 38 |
| Time-RCD (zero-shot, multivariate checkpoint) | 99 | +0.038 | +0.005 to +0.070 | 0.0183 | 61 / 33 |
| OmniAnomaly (trained per series on the prefix, TSB-AD hyperparameters) | 99 | +0.040 | +0.011 to +0.069 | 0.0170 | 56 / 39 |
| LSTMAD (trained per series on the prefix, TSB-AD hyperparameters) | 99 | +0.045 | +0.017 to +0.073 | 0.0039 | 58 / 35 |
| Random score | 99 | +0.057 | +0.032 to +0.082 | 0.0008 | 54 / 38 |
| Constant score | 99 | +0.059 | +0.035 to +0.084 | 0.0004 | 54 / 37 |
| Squared difference | 99 | +0.062 | +0.036 to +0.088 | 0.0001 | 59 / 31 |
| CNN (trained per series on the prefix, TSB-AD hyperparameters) | 99 | +0.063 | +0.034 to +0.090 | 0.0001 | 63 / 28 |
| Moving variance (96) | 99 | +0.065 | +0.033 to +0.099 | 0.0002 | 63 / 26 |
| Ours, single model (seed 0), frozen inference + prefix calibration + RMS over channels | 99 | +0.113 | +0.076 to +0.147 | 0.0000 | 76 / 16 |
| Ours, mean of four models, frozen inference + prefix calibration + RMS over channels | 99 | +0.116 | +0.079 to +0.152 | 0.0000 | 78 / 18 |

### Post-hoc variant: single model, prefix and later data scored apart + alignment: paired differences on track PB

Ours minus the baseline per series; wins and losses beyond 0.01.

| Against | Series | Difference | 95% CI | p | Wins / losses |
|---|---|---|---|---|---|
| Time-RCD (zero-shot, univariate checkpoint per channel, mean over channels) | 99 | -0.062 | -0.103 to -0.025 | 0.0077 | 36 / 58 |
| PCA | 99 | -0.011 | -0.045 to +0.021 | 0.7561 | 43 / 53 |
| AxonAD (trained per series on the prefix, TSB-AD hyperparameters) | 99 | -0.007 | -0.035 to +0.018 | 0.7428 | 47 / 49 |
| Syntropic (prefix statistics + Time-RCD, per channel, mean over channels; reads the train split) | 99 | +0.014 | -0.022 to +0.048 | 0.2581 | 50 / 44 |
| Time-RCD (zero-shot, multivariate checkpoint) | 99 | +0.018 | -0.013 to +0.048 | 0.1408 | 61 / 37 |
| OmniAnomaly (trained per series on the prefix, TSB-AD hyperparameters) | 99 | +0.020 | -0.004 to +0.043 | 0.1307 | 50 / 39 |
| LSTMAD (trained per series on the prefix, TSB-AD hyperparameters) | 99 | +0.026 | +0.003 to +0.046 | 0.0125 | 56 / 33 |
| Random score | 99 | +0.038 | +0.021 to +0.053 | 0.0003 | 53 / 30 |
| Constant score | 99 | +0.040 | +0.023 to +0.055 | 0.0000 | 54 / 27 |
| Squared difference | 99 | +0.042 | +0.022 to +0.060 | 0.0000 | 63 / 27 |
| CNN (trained per series on the prefix, TSB-AD hyperparameters) | 99 | +0.043 | +0.019 to +0.064 | 0.0000 | 66 / 23 |
| Moving variance (96) | 99 | +0.045 | +0.019 to +0.070 | 0.0002 | 68 / 25 |
| Ours, single model (seed 0), frozen inference + prefix calibration + RMS over channels | 99 | +0.093 | +0.057 to +0.128 | 0.0000 | 78 / 19 |
| Ours, mean of four models, frozen inference + prefix calibration + RMS over channels | 99 | +0.097 | +0.058 to +0.132 | 0.0000 | 80 / 19 |

