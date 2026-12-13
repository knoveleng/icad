<!-- Rendered from ablation_M.json; regenerate, do not edit. -->

# Ablations on TSB-AD-M

Mean VUS-PR per split; in brackets the paired difference to the base entry (Ours, single model (seed 0), frozen inference + prefix calibration + RMS over channels), with * where the Wilcoxon signed-rank p-value is below 0.05. Empty cells are entries without complete results on that split.

| Entry | eval (180) | tuning (20) |
|---|---|---|
| Ours, mean of four models, frozen inference + prefix calibration + RMS over channels | 0.598 (+0.015*) | 0.705 (+0.021) |
| Post-evaluation variant: mean of four models, channels with fewer than 32 distinct values left out | 0.620 (+0.037*) |  |
| Ablation of the frozen single model: mean of three models (seeds 0, 1, 2) | 0.587 (+0.005*) | 0.714 (+0.029) |
| Ablation of the frozen single model: mean of two models (seeds 0, 1) | 0.587 (+0.005*) | 0.708 (+0.023) |
| Ours, single model (seed 0), frozen inference + prefix calibration + RMS over channels | 0.582 | 0.684 |
| Post-evaluation variant: single model (seed 0), channels with fewer than 32 distinct values left out | 0.599 (+0.016*) | 0.704 (+0.019*) |
| Ours, single model (seed 1), frozen inference + prefix calibration + RMS over channels | 0.582 (-0.001) | 0.705 (+0.021) |
| Ours, single model (seed 2), frozen inference + prefix calibration + RMS over channels | 0.579 (-0.004) | 0.717 (+0.032) |
| Ours, single model (intermittent-activity prior), frozen inference + prefix calibration + RMS over channels | 0.590 (+0.008) | 0.635 (-0.049) |
| Ours, single model (seed 3, intermittent-activity prior; control for the distilled model) |  | 0.616 (-0.068) |
| Ours, one model distilled from the four (teachers only), frozen inference settings |  | 0.692 (+0.008) |
| Ours, one model distilled from the four (half teachers, half labels), frozen inference settings | 0.602 (+0.019*) | 0.678 (-0.006) |
| Ours, one model distilled from the four (half teachers, half labels), student seed 4 | 0.602 (+0.020) | 0.684 (-0.000) |
| Post-evaluation variant: one model distilled from the four, channels with fewer than 32 distinct values left out | 0.619 (+0.037*) |  |
| Post-evaluation variant: one model distilled from the four (student seed 4), channels with fewer than 32 distinct values left out | 0.612 (+0.029*) |  |
| Ours, single model (seed 0), frozen inference | 0.565 (-0.018*) | 0.659 (-0.026) |
| Ablation of the frozen single model: no prefix calibration | 0.578 (-0.005*) | 0.676 (-0.008) |
| Ablation of the frozen single model: mean over channels instead of RMS | 0.572 (-0.010*) | 0.675 (-0.010) |
| Ablation of the frozen single model: no training prefix: 16 random windows of the series as references (25th percentile), no calibration | 0.542 (-0.040*) | 0.624 (-0.061*) |
| Ablation of the frozen single model: prefix not trusted | 0.565 (-0.018*) | 0.676 (-0.008*) |
| Ablation of the frozen single model: 1 prefix reference | 0.565 (-0.017*) | 0.647 (-0.037) |
| Ablation of the frozen single model: 4 prefix references | 0.577 (-0.006) | 0.683 (-0.001) |
| Ablation of the frozen single model: references combined by mean instead of minimum | 0.581 (-0.001) | 0.685 (+0.001) |
| Ablation of the frozen single model: mean pooling only | 0.587 (+0.005) | 0.683 (-0.001) |
| Ablation of the frozen single model: native resolution only | 0.422 (-0.161*) | 0.446 (-0.239*) |
| Ablation of the frozen single model: resolutions 1 to 8 | 0.563 (-0.020*) | 0.644 (-0.040*) |
| Ablation of the frozen single model: two-valued channels scored | 0.497 (-0.086*) | 0.607 (-0.077*) |
| Ablation of the frozen single model: base prior (no label margins, no frequent outliers) | 0.527 (-0.056*) | 0.621 (-0.063) |
| The same ablation retrained on the current generator with the step budget of the frozen model (64,000 steps) | 0.546 (-0.037) | 0.644 (-0.040) |
| Ablation of the frozen single model: prior with label margins, without frequent outliers | 0.572 (-0.010) | 0.633 (-0.051) |
| Ablation of the frozen single model: 14M-parameter model on the mixture prior | 0.605 (+0.023) | 0.656 (-0.028) |

## eval: paired differences to the base entry

| Entry | Difference | 95% CI | p | Wins / losses (beyond 0.01) |
|---|---|---|---|---|
| Ours, mean of four models, frozen inference + prefix calibration + RMS over channels | +0.015 | +0.008 to +0.024 | 0.0002 | 69 / 32 |
| Post-evaluation variant: mean of four models, channels with fewer than 32 distinct values left out | +0.037 | +0.023 to +0.053 | 0.0000 | 76 / 40 |
| Ablation of the frozen single model: mean of three models (seeds 0, 1, 2) | +0.005 | +0.000 to +0.010 | 0.0058 | 54 / 30 |
| Ablation of the frozen single model: mean of two models (seeds 0, 1) | +0.005 | +0.001 to +0.009 | 0.0102 | 47 / 28 |
| Post-evaluation variant: single model (seed 0), channels with fewer than 32 distinct values left out | +0.016 | +0.007 to +0.026 | 0.0004 | 27 / 10 |
| Ours, single model (seed 1), frozen inference + prefix calibration + RMS over channels | -0.001 | -0.008 to +0.006 | 0.9793 | 51 / 46 |
| Ours, single model (seed 2), frozen inference + prefix calibration + RMS over channels | -0.004 | -0.013 to +0.005 | 0.8066 | 55 / 54 |
| Ours, single model (intermittent-activity prior), frozen inference + prefix calibration + RMS over channels | +0.008 | -0.016 to +0.030 | 0.5851 | 64 / 84 |
| Ours, one model distilled from the four (half teachers, half labels), frozen inference settings | +0.019 | +0.006 to +0.033 | 0.0347 | 71 / 50 |
| Ours, one model distilled from the four (half teachers, half labels), student seed 4 | +0.020 | +0.006 to +0.034 | 0.0676 | 64 / 48 |
| Post-evaluation variant: one model distilled from the four, channels with fewer than 32 distinct values left out | +0.037 | +0.019 to +0.055 | 0.0087 | 77 / 56 |
| Post-evaluation variant: one model distilled from the four (student seed 4), channels with fewer than 32 distinct values left out | +0.029 | +0.014 to +0.046 | 0.0244 | 73 / 53 |
| Ours, single model (seed 0), frozen inference | -0.018 | -0.025 to -0.010 | 0.0000 | 22 / 61 |
| Ablation of the frozen single model: no prefix calibration | -0.005 | -0.009 to -0.000 | 0.0025 | 21 / 35 |
| Ablation of the frozen single model: mean over channels instead of RMS | -0.010 | -0.016 to -0.005 | 0.0002 | 22 / 46 |
| Ablation of the frozen single model: no training prefix: 16 random windows of the series as references (25th percentile), no calibration | -0.040 | -0.060 to -0.025 | 0.0000 | 18 / 92 |
| Ablation of the frozen single model: prefix not trusted | -0.018 | -0.033 to -0.007 | 0.0000 | 0 / 36 |
| Ablation of the frozen single model: 1 prefix reference | -0.017 | -0.031 to -0.005 | 0.0117 | 40 / 67 |
| Ablation of the frozen single model: 4 prefix references | -0.006 | -0.012 to -0.001 | 0.1112 | 32 / 43 |
| Ablation of the frozen single model: references combined by mean instead of minimum | -0.001 | -0.007 to +0.004 | 0.0777 | 23 / 37 |
| Ablation of the frozen single model: mean pooling only | +0.005 | -0.001 to +0.010 | 0.8771 | 47 / 46 |
| Ablation of the frozen single model: native resolution only | -0.161 | -0.196 to -0.128 | 0.0000 | 23 / 133 |
| Ablation of the frozen single model: resolutions 1 to 8 | -0.020 | -0.031 to -0.009 | 0.0000 | 28 / 77 |
| Ablation of the frozen single model: two-valued channels scored | -0.086 | -0.117 to -0.058 | 0.0000 | 4 / 49 |
| Ablation of the frozen single model: base prior (no label margins, no frequent outliers) | -0.056 | -0.084 to -0.029 | 0.0003 | 52 / 82 |
| The same ablation retrained on the current generator with the step budget of the frozen model (64,000 steps) | -0.037 | -0.063 to -0.010 | 0.3342 | 73 / 70 |
| Ablation of the frozen single model: prior with label margins, without frequent outliers | -0.010 | -0.030 to +0.009 | 0.1606 | 48 / 67 |
| Ablation of the frozen single model: 14M-parameter model on the mixture prior | +0.023 | -0.000 to +0.045 | 0.3316 | 75 / 77 |

## tuning: paired differences to the base entry

| Entry | Difference | 95% CI | p | Wins / losses (beyond 0.01) |
|---|---|---|---|---|
| Ours, mean of four models, frozen inference + prefix calibration + RMS over channels | +0.021 | -0.012 to +0.055 | 0.2774 | 7 / 4 |
| Ablation of the frozen single model: mean of three models (seeds 0, 1, 2) | +0.029 | +0.001 to +0.074 | 0.1054 | 7 / 3 |
| Ablation of the frozen single model: mean of two models (seeds 0, 1) | +0.023 | -0.004 to +0.065 | 0.2943 | 7 / 3 |
| Post-evaluation variant: single model (seed 0), channels with fewer than 32 distinct values left out | +0.019 | +0.000 to +0.050 | 0.0425 | 2 / 0 |
| Ours, single model (seed 1), frozen inference + prefix calibration + RMS over channels | +0.021 | -0.019 to +0.073 | 0.9273 | 7 / 6 |
| Ours, single model (seed 2), frozen inference + prefix calibration + RMS over channels | +0.032 | -0.003 to +0.083 | 0.3488 | 7 / 5 |
| Ours, single model (intermittent-activity prior), frozen inference + prefix calibration + RMS over channels | -0.049 | -0.144 to +0.030 | 0.4980 | 5 / 9 |
| Ours, single model (seed 3, intermittent-activity prior; control for the distilled model) | -0.068 | -0.169 to +0.008 | 0.2455 | 6 / 10 |
| Ours, one model distilled from the four (teachers only), frozen inference settings | +0.008 | -0.031 to +0.043 | 0.7562 | 6 / 5 |
| Ours, one model distilled from the four (half teachers, half labels), frozen inference settings | -0.006 | -0.079 to +0.046 | 0.5459 | 8 / 6 |
| Ours, one model distilled from the four (half teachers, half labels), student seed 4 | -0.000 | -0.070 to +0.057 | 0.3884 | 9 / 6 |
| Ours, single model (seed 0), frozen inference | -0.026 | -0.052 to -0.000 | 0.0759 | 3 / 7 |
| Ablation of the frozen single model: no prefix calibration | -0.008 | -0.018 to +0.002 | 0.1118 | 3 / 8 |
| Ablation of the frozen single model: mean over channels instead of RMS | -0.010 | -0.027 to +0.006 | 0.2775 | 4 / 4 |
| Ablation of the frozen single model: no training prefix: 16 random windows of the series as references (25th percentile), no calibration | -0.061 | -0.095 to -0.029 | 0.0010 | 1 / 14 |
| Ablation of the frozen single model: prefix not trusted | -0.008 | -0.019 to -0.001 | 0.0022 | 0 / 3 |
| Ablation of the frozen single model: 1 prefix reference | -0.037 | -0.124 to +0.019 | 0.5217 | 6 / 8 |
| Ablation of the frozen single model: 4 prefix references | -0.001 | -0.015 to +0.014 | 0.7012 | 5 / 6 |
| Ablation of the frozen single model: references combined by mean instead of minimum | +0.001 | -0.014 to +0.017 | 0.8767 | 5 / 5 |
| Ablation of the frozen single model: mean pooling only | -0.001 | -0.015 to +0.016 | 0.3488 | 5 / 7 |
| Ablation of the frozen single model: native resolution only | -0.239 | -0.353 to -0.137 | 0.0000 | 1 / 17 |
| Ablation of the frozen single model: resolutions 1 to 8 | -0.040 | -0.068 to -0.016 | 0.0191 | 1 / 10 |
| Ablation of the frozen single model: two-valued channels scored | -0.077 | -0.148 to -0.020 | 0.0051 | 0 / 8 |
| Ablation of the frozen single model: base prior (no label margins, no frequent outliers) | -0.063 | -0.125 to -0.015 | 0.0583 | 5 / 11 |
| The same ablation retrained on the current generator with the step budget of the frozen model (64,000 steps) | -0.040 | -0.097 to +0.009 | 0.2305 | 7 / 11 |
| Ablation of the frozen single model: prior with label margins, without frequent outliers | -0.051 | -0.140 to +0.014 | 0.2024 | 7 / 11 |
| Ablation of the frozen single model: 14M-parameter model on the mixture prior | -0.028 | -0.119 to +0.044 | 0.5459 | 10 / 6 |
