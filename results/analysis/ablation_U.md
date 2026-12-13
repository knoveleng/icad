<!-- Rendered from ablation_U.json; regenerate, do not edit. -->

# Ablations on TSB-AD-U

Mean VUS-PR per split; in brackets the paired difference to the base entry (Ours, single model (seed 0), frozen inference + prefix calibration + RMS over channels), with * where the Wilcoxon signed-rank p-value is below 0.05. Empty cells are entries without complete results on that split.

| Entry | eval (350) | tuning (48) | spare (472) |
|---|---|---|---|
| Ours, mean of four models, frozen inference + prefix calibration + RMS over channels | 0.718 (+0.025*) | 0.685 (+0.028*) | 0.735 (+0.014*) |
| Ablation of the frozen single model: mean of three models (seeds 0, 1, 2) | 0.705 (+0.011*) | 0.663 (+0.005) | 0.729 (+0.007*) |
| Ablation of the frozen single model: mean of two models (seeds 0, 1) | 0.699 (+0.005) | 0.656 (-0.001) | 0.722 (+0.001) |
| Ours, single model (seed 0), frozen inference + prefix calibration + RMS over channels | 0.694 | 0.657 | 0.721 |
| Ours, single model (seed 1), frozen inference + prefix calibration + RMS over channels | 0.696 (+0.002) | 0.641 (-0.017) | 0.713 (-0.008) |
| Ours, single model (seed 2), frozen inference + prefix calibration + RMS over channels | 0.712 (+0.018*) | 0.674 (+0.016) | 0.724 (+0.003) |
| Ours, single model (intermittent-activity prior), frozen inference + prefix calibration + RMS over channels | 0.690 (-0.004) | 0.651 (-0.006) | 0.713 (-0.008) |
| Ours, single model (seed 3, intermittent-activity prior; control for the distilled model) |  | 0.634 (-0.023) | 0.714 (-0.007) |
| Ours, one model distilled from the four (teachers only), frozen inference settings |  | 0.669 (+0.012) | 0.728 (+0.007*) |
| Ours, one model distilled from the four (half teachers, half labels), frozen inference settings | 0.715 (+0.021*) | 0.666 (+0.009) | 0.738 (+0.016*) |
| Ours, one model distilled from the four (half teachers, half labels), student seed 4 | 0.722 (+0.028*) | 0.686 (+0.028) | 0.731 (+0.010*) |
| Ours, single model (seed 0), frozen inference | 0.691 (-0.003) | 0.657 (-0.000) | 0.724 (+0.002) |
| Ablation of the frozen single model: no training prefix: 16 random windows of the series as references (25th percentile), no calibration | 0.674 (-0.020*) | 0.653 (-0.004) | 0.700 (-0.021*) |
| Ablation of the frozen single model: prefix not trusted | 0.683 (-0.011*) | 0.655 (-0.003*) | 0.711 (-0.010*) |
| Ablation of the frozen single model: 1 prefix reference | 0.691 (-0.003*) | 0.637 (-0.020) | 0.694 (-0.027*) |
| Ablation of the frozen single model: 4 prefix references | 0.691 (-0.003*) | 0.648 (-0.010*) | 0.718 (-0.004*) |
| Ablation of the frozen single model: references combined by mean instead of minimum | 0.691 (-0.003*) | 0.654 (-0.003) | 0.713 (-0.008*) |
| Ablation of the frozen single model: mean pooling only | 0.685 (-0.009*) | 0.650 (-0.007) | 0.698 (-0.024*) |
| Ablation of the frozen single model: native resolution only | 0.495 (-0.199*) | 0.518 (-0.139*) | 0.655 (-0.066*) |
| Ablation of the frozen single model: resolutions 1 to 8 | 0.659 (-0.035*) | 0.643 (-0.015) | 0.711 (-0.010*) |
| Ablation of the frozen single model: two-valued channels scored | 0.694 (+0.000) | 0.657 (+0.000) | 0.721 (+0.000) |
| Ablation of the frozen single model: base prior (no label margins, no frequent outliers) | 0.649 (-0.045*) | 0.581 (-0.076*) | 0.657 (-0.064*) |
| The same ablation retrained on the current generator with the step budget of the frozen model (64,000 steps) | 0.664 (-0.030*) | 0.599 (-0.058*) | 0.670 (-0.052*) |
| Ablation of the frozen single model: prior with label margins, without frequent outliers | 0.707 (+0.013) | 0.684 (+0.026) | 0.648 (-0.073*) |
| Ablation of the frozen single model: 14M-parameter model on the mixture prior | 0.682 (-0.012) | 0.643 (-0.015) | 0.730 (+0.009) |

## eval: paired differences to the base entry

| Entry | Difference | 95% CI | p | Wins / losses (beyond 0.01) |
|---|---|---|---|---|
| Ours, mean of four models, frozen inference + prefix calibration + RMS over channels | +0.025 | +0.015 to +0.035 | 0.0000 | 134 / 66 |
| Ablation of the frozen single model: mean of three models (seeds 0, 1, 2) | +0.011 | +0.006 to +0.017 | 0.0000 | 106 / 48 |
| Ablation of the frozen single model: mean of two models (seeds 0, 1) | +0.005 | -0.000 to +0.011 | 0.1605 | 92 / 75 |
| Ours, single model (seed 1), frozen inference + prefix calibration + RMS over channels | +0.002 | -0.007 to +0.012 | 0.1425 | 94 / 120 |
| Ours, single model (seed 2), frozen inference + prefix calibration + RMS over channels | +0.018 | +0.009 to +0.029 | 0.0094 | 112 / 80 |
| Ours, single model (intermittent-activity prior), frozen inference + prefix calibration + RMS over channels | -0.004 | -0.026 to +0.018 | 0.0790 | 119 / 141 |
| Ours, one model distilled from the four (half teachers, half labels), frozen inference settings | +0.021 | +0.007 to +0.037 | 0.0357 | 125 / 102 |
| Ours, one model distilled from the four (half teachers, half labels), student seed 4 | +0.028 | +0.012 to +0.045 | 0.0440 | 124 / 95 |
| Ours, single model (seed 0), frozen inference | -0.003 | -0.009 to +0.002 | 0.9339 | 42 / 37 |
| Ablation of the frozen single model: no training prefix: 16 random windows of the series as references (25th percentile), no calibration | -0.020 | -0.030 to -0.010 | 0.0000 | 37 / 100 |
| Ablation of the frozen single model: prefix not trusted | -0.011 | -0.017 to -0.006 | 0.0000 | 1 / 52 |
| Ablation of the frozen single model: 1 prefix reference | -0.003 | -0.018 to +0.012 | 0.0102 | 82 / 121 |
| Ablation of the frozen single model: 4 prefix references | -0.003 | -0.010 to +0.006 | 0.0041 | 54 / 88 |
| Ablation of the frozen single model: references combined by mean instead of minimum | -0.003 | -0.007 to +0.002 | 0.0128 | 41 / 66 |
| Ablation of the frozen single model: mean pooling only | -0.009 | -0.018 to +0.002 | 0.0016 | 80 / 131 |
| Ablation of the frozen single model: native resolution only | -0.199 | -0.230 to -0.168 | 0.0000 | 60 / 230 |
| Ablation of the frozen single model: resolutions 1 to 8 | -0.035 | -0.046 to -0.025 | 0.0000 | 45 / 114 |
| Ablation of the frozen single model: two-valued channels scored | +0.000 | +0.000 to +0.000 | 1.0000 | 0 / 0 |
| Ablation of the frozen single model: base prior (no label margins, no frequent outliers) | -0.045 | -0.063 to -0.027 | 0.0000 | 91 / 174 |
| The same ablation retrained on the current generator with the step budget of the frozen model (64,000 steps) | -0.030 | -0.047 to -0.014 | 0.0010 | 126 / 162 |
| Ablation of the frozen single model: prior with label margins, without frequent outliers | +0.013 | -0.002 to +0.028 | 0.9471 | 118 / 127 |
| Ablation of the frozen single model: 14M-parameter model on the mixture prior | -0.012 | -0.034 to +0.009 | 0.3663 | 122 / 133 |

## tuning: paired differences to the base entry

| Entry | Difference | 95% CI | p | Wins / losses (beyond 0.01) |
|---|---|---|---|---|
| Ours, mean of four models, frozen inference + prefix calibration + RMS over channels | +0.028 | +0.007 to +0.058 | 0.0248 | 18 / 9 |
| Ablation of the frozen single model: mean of three models (seeds 0, 1, 2) | +0.005 | -0.007 to +0.019 | 0.7411 | 11 / 12 |
| Ablation of the frozen single model: mean of two models (seeds 0, 1) | -0.001 | -0.022 to +0.017 | 0.8675 | 9 / 11 |
| Ours, single model (seed 1), frozen inference + prefix calibration + RMS over channels | -0.017 | -0.052 to +0.014 | 0.0507 | 8 / 21 |
| Ours, single model (seed 2), frozen inference + prefix calibration + RMS over channels | +0.016 | -0.003 to +0.039 | 0.4033 | 10 / 16 |
| Ours, single model (intermittent-activity prior), frozen inference + prefix calibration + RMS over channels | -0.006 | -0.068 to +0.057 | 0.7689 | 13 / 17 |
| Ours, single model (seed 3, intermittent-activity prior; control for the distilled model) | -0.023 | -0.088 to +0.042 | 0.7977 | 15 / 17 |
| Ours, one model distilled from the four (teachers only), frozen inference settings | +0.012 | -0.003 to +0.029 | 0.1452 | 16 / 9 |
| Ours, one model distilled from the four (half teachers, half labels), frozen inference settings | +0.009 | -0.017 to +0.034 | 0.2907 | 18 / 12 |
| Ours, one model distilled from the four (half teachers, half labels), student seed 4 | +0.028 | -0.015 to +0.078 | 0.3332 | 17 / 13 |
| Ours, single model (seed 0), frozen inference | -0.000 | -0.002 to +0.001 | 0.6529 | 2 / 2 |
| Ablation of the frozen single model: no training prefix: 16 random windows of the series as references (25th percentile), no calibration | -0.004 | -0.013 to +0.003 | 0.3532 | 5 / 4 |
| Ablation of the frozen single model: prefix not trusted | -0.003 | -0.006 to -0.000 | 0.0051 | 0 / 3 |
| Ablation of the frozen single model: 1 prefix reference | -0.020 | -0.045 to +0.000 | 0.2113 | 11 / 14 |
| Ablation of the frozen single model: 4 prefix references | -0.010 | -0.023 to +0.001 | 0.0167 | 4 / 13 |
| Ablation of the frozen single model: references combined by mean instead of minimum | -0.003 | -0.009 to +0.002 | 0.4691 | 3 / 5 |
| Ablation of the frozen single model: mean pooling only | -0.007 | -0.024 to +0.010 | 0.0806 | 9 / 18 |
| Ablation of the frozen single model: native resolution only | -0.139 | -0.228 to -0.050 | 0.0011 | 9 / 30 |
| Ablation of the frozen single model: resolutions 1 to 8 | -0.015 | -0.038 to +0.003 | 0.0780 | 4 / 12 |
| Ablation of the frozen single model: two-valued channels scored | +0.000 | +0.000 to +0.000 | 1.0000 | 0 / 0 |
| Ablation of the frozen single model: base prior (no label margins, no frequent outliers) | -0.076 | -0.125 to -0.037 | 0.0010 | 9 / 25 |
| The same ablation retrained on the current generator with the step budget of the frozen model (64,000 steps) | -0.058 | -0.110 to -0.012 | 0.0055 | 9 / 25 |
| Ablation of the frozen single model: prior with label margins, without frequent outliers | +0.026 | -0.028 to +0.083 | 0.8857 | 15 / 16 |
| Ablation of the frozen single model: 14M-parameter model on the mixture prior | -0.015 | -0.071 to +0.036 | 0.9751 | 15 / 18 |

## spare: paired differences to the base entry

| Entry | Difference | 95% CI | p | Wins / losses (beyond 0.01) |
|---|---|---|---|---|
| Ours, mean of four models, frozen inference + prefix calibration + RMS over channels | +0.014 | +0.007 to +0.021 | 0.0000 | 108 / 52 |
| Ablation of the frozen single model: mean of three models (seeds 0, 1, 2) | +0.007 | +0.002 to +0.014 | 0.0077 | 90 / 64 |
| Ablation of the frozen single model: mean of two models (seeds 0, 1) | +0.001 | -0.003 to +0.005 | 0.5292 | 68 / 63 |
| Ours, single model (seed 1), frozen inference + prefix calibration + RMS over channels | -0.008 | -0.015 to -0.002 | 0.0720 | 81 / 98 |
| Ours, single model (seed 2), frozen inference + prefix calibration + RMS over channels | +0.003 | -0.004 to +0.010 | 0.1397 | 108 / 86 |
| Ours, single model (intermittent-activity prior), frozen inference + prefix calibration + RMS over channels | -0.008 | -0.021 to +0.005 | 0.1478 | 118 / 136 |
| Ours, single model (seed 3, intermittent-activity prior; control for the distilled model) | -0.007 | -0.022 to +0.009 | 0.1494 | 114 / 138 |
| Ours, one model distilled from the four (teachers only), frozen inference settings | +0.007 | +0.000 to +0.013 | 0.0012 | 107 / 67 |
| Ours, one model distilled from the four (half teachers, half labels), frozen inference settings | +0.016 | +0.007 to +0.027 | 0.0002 | 129 / 77 |
| Ours, one model distilled from the four (half teachers, half labels), student seed 4 | +0.010 | +0.001 to +0.018 | 0.0009 | 123 / 75 |
| Ours, single model (seed 0), frozen inference | +0.002 | +0.001 to +0.005 | 0.0824 | 40 / 25 |
| Ablation of the frozen single model: no training prefix: 16 random windows of the series as references (25th percentile), no calibration | -0.021 | -0.031 to -0.013 | 0.0000 | 26 / 83 |
| Ablation of the frozen single model: prefix not trusted | -0.010 | -0.017 to -0.005 | 0.0000 | 0 / 33 |
| Ablation of the frozen single model: 1 prefix reference | -0.027 | -0.039 to -0.016 | 0.0000 | 54 / 142 |
| Ablation of the frozen single model: 4 prefix references | -0.004 | -0.010 to +0.003 | 0.0002 | 50 / 94 |
| Ablation of the frozen single model: references combined by mean instead of minimum | -0.008 | -0.013 to -0.005 | 0.0000 | 21 / 67 |
| Ablation of the frozen single model: mean pooling only | -0.024 | -0.032 to -0.016 | 0.0000 | 59 / 157 |
| Ablation of the frozen single model: native resolution only | -0.066 | -0.088 to -0.047 | 0.0000 | 81 / 224 |
| Ablation of the frozen single model: resolutions 1 to 8 | -0.010 | -0.018 to -0.003 | 0.0344 | 54 / 74 |
| Ablation of the frozen single model: two-valued channels scored | +0.000 | +0.000 to +0.000 | 1.0000 | 0 / 0 |
| Ablation of the frozen single model: base prior (no label margins, no frequent outliers) | -0.064 | -0.079 to -0.051 | 0.0000 | 73 / 247 |
| The same ablation retrained on the current generator with the step budget of the frozen model (64,000 steps) | -0.052 | -0.065 to -0.038 | 0.0000 | 88 / 236 |
| Ablation of the frozen single model: prior with label margins, without frequent outliers | -0.073 | -0.090 to -0.056 | 0.0000 | 99 / 238 |
| Ablation of the frozen single model: 14M-parameter model on the mixture prior | +0.009 | -0.006 to +0.025 | 0.9630 | 121 / 128 |
