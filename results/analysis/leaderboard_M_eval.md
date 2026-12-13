<!-- Rendered from leaderboard_M_eval.json; regenerate, do not edit. -->

# TSB-AD-M eval split (180 series, region: full)

Mean VUS-PR with 95% bootstrap interval over series; average rank over the 180 series shared by the detectors that cover the split. F1-family columns are oracle maxima over thresholds.

| Detector | n | VUS-PR | 95% CI | Avg rank | AUC-PR | VUS-ROC | AUC-ROC | Standard-F1 | PA-F1 |
|---|---|---|---|---|---|---|---|---|---|
| Ours P1, prefix reference, 6 scales | 10/180 | 0.994 | 0.993–0.995 | – | 0.994 | 0.999 | 0.999 | 0.973 | 1.000 |
| Ours P1, 4 random references, 6 scales | 10/180 | 0.983 | 0.983–0.984 | – | 0.983 | 0.998 | 0.998 | 0.949 | 1.000 |
| Ours P9c, 16 prefix references by minimum (random fallback: 25th percentile), both poolings | 10/180 | 0.976 | 0.974–0.979 | – | 0.971 | 0.998 | 0.997 | 0.955 | 0.998 |
| Ours P9c, best inference, two-valued channels not scored | 10/180 | 0.976 | 0.974–0.979 | – | 0.971 | 0.998 | 0.997 | 0.955 | 0.998 |
| Ours, mean of four models, frozen inference | 10/180 | 0.976 | 0.974–0.978 | – | 0.971 | 0.998 | 0.997 | 0.959 | 0.998 |
| Ours, mean of three P9c seeds and the P12a model, best inference | 10/180 | 0.973 | 0.970–0.976 | – | 0.968 | 0.998 | 0.997 | 0.950 | 0.998 |
| Ours, mean of three P9c seeds and the P12a model, two-valued channels not scored | 10/180 | 0.973 | 0.970–0.976 | – | 0.968 | 0.998 | 0.997 | 0.950 | 0.998 |
| PCA | 10/180 | 0.973 | 0.970–0.975 | – | 0.967 | 0.998 | 0.998 | 0.982 | 0.998 |
| Ours, one 14M model on the mixture prior, frozen inference | 10/180 | 0.964 | 0.959–0.970 | – | 0.961 | 0.996 | 0.995 | 0.923 | 0.994 |
| TSPulse (zero-shot) | 10/180 | 0.961 | 0.961–0.961 | – | 0.957 | 0.998 | 0.998 | 0.980 | 0.998 |
| Ours P6c, label margins always and up to 32, 4 random references, 6 scales | 10/180 | 0.959 | 0.957–0.962 | – | 0.957 | 0.996 | 0.995 | 0.919 | 0.996 |
| Ours P9c, training seed 2, 4 random references, 6 scales | 10/180 | 0.943 | 0.941–0.944 | – | 0.938 | 0.994 | 0.993 | 0.902 | 0.998 |
| Ours P9c, P7a prior and frequent outliers, 4 random references, 6 scales | 10/180 | 0.943 | 0.938–0.947 | – | 0.938 | 0.994 | 0.994 | 0.906 | 0.998 |
| Ours P1, previous-window reference, 6 scales | 10/180 | 0.942 | 0.942–0.942 | – | 0.940 | 0.992 | 0.992 | 0.883 | 0.999 |
| Ours P7a, label margins always and up to 128, 4 random references, 6 scales | 10/180 | 0.937 | 0.932–0.942 | – | 0.933 | 0.993 | 0.992 | 0.890 | 0.994 |
| Ours P9c, training seed 1, 4 random references, 6 scales | 10/180 | 0.915 | 0.908–0.921 | – | 0.910 | 0.990 | 0.990 | 0.866 | 0.996 |
| Ours P9c, 16 references by minimum, mean and extremum pooling, 6 scales | 10/180 | 0.914 | 0.903–0.925 | – | 0.906 | 0.991 | 0.990 | 0.895 | 0.997 |
| Ours P1, no reference, 6 scales | 10/180 | 0.784 | 0.757–0.811 | – | 0.785 | 0.959 | 0.959 | 0.792 | 0.989 |
| Post-evaluation variant: mean of four models, channels with fewer than 32 distinct values left out | 180/180 | 0.620 | 0.571–0.668 | 9.88 | 0.616 | 0.956 | 0.952 | 0.652 | 0.875 |
| Ablation of the frozen single model: 14M-parameter model on the mixture prior | 180/180 | 0.605 | 0.558–0.654 | 12.77 | 0.603 | 0.945 | 0.942 | 0.634 | 0.845 |
| Post-evaluation variant: single model (seed 0), channels with fewer than 32 distinct values left out | 180/180 | 0.599 | 0.551–0.646 | 10.89 | 0.593 | 0.953 | 0.948 | 0.630 | 0.864 |
| Ours, mean of four models, frozen inference + prefix calibration + RMS over channels | 180/180 | 0.598 | 0.546–0.650 | 10.36 | 0.594 | 0.945 | 0.940 | 0.626 | 0.851 |
| Ours, single model (intermittent-activity prior), frozen inference + prefix calibration + RMS over channels | 180/180 | 0.590 | 0.540–0.641 | 14.20 | 0.590 | 0.941 | 0.939 | 0.623 | 0.815 |
| Ablation of the frozen single model: mean of three models (seeds 0, 1, 2) | 180/180 | 0.587 | 0.535–0.639 | 11.19 | 0.583 | 0.943 | 0.936 | 0.614 | 0.849 |
| Ablation of the frozen single model: mean of two models (seeds 0, 1) | 180/180 | 0.587 | 0.536–0.639 | 11.94 | 0.582 | 0.943 | 0.936 | 0.614 | 0.848 |
| Ablation of the frozen single model: mean pooling only | 180/180 | 0.587 | 0.536–0.638 | 13.06 | 0.580 | 0.943 | 0.937 | 0.610 | 0.836 |
| Ours, single model (seed 0), frozen inference + prefix calibration + RMS over channels | 180/180 | 0.582 | 0.531–0.633 | 12.02 | 0.577 | 0.942 | 0.935 | 0.607 | 0.842 |
| Ours, single model (seed 1), frozen inference + prefix calibration + RMS over channels | 180/180 | 0.582 | 0.530–0.633 | 12.96 | 0.577 | 0.939 | 0.933 | 0.611 | 0.843 |
| Ablation of the frozen single model: references combined by mean instead of minimum | 180/180 | 0.581 | 0.530–0.632 | 12.55 | 0.576 | 0.940 | 0.934 | 0.610 | 0.850 |
| Ours, single model (seed 2), frozen inference + prefix calibration + RMS over channels | 180/180 | 0.579 | 0.525–0.631 | 12.18 | 0.576 | 0.938 | 0.930 | 0.603 | 0.846 |
| Ablation of the frozen single model: no prefix calibration | 180/180 | 0.578 | 0.525–0.629 | 14.17 | 0.572 | 0.930 | 0.923 | 0.597 | 0.823 |
| Ablation of the frozen single model: 4 prefix references | 180/180 | 0.577 | 0.525–0.627 | 13.01 | 0.571 | 0.940 | 0.934 | 0.606 | 0.846 |
| Ablation of the frozen single model: mean over channels instead of RMS | 180/180 | 0.572 | 0.521–0.624 | 14.75 | 0.570 | 0.938 | 0.932 | 0.600 | 0.821 |
| Ablation of the frozen single model: prior with label margins, without frequent outliers | 180/180 | 0.572 | 0.522–0.623 | 12.87 | 0.550 | 0.924 | 0.906 | 0.579 | 0.780 |
| Ablation of the frozen single model: 1 prefix reference | 180/180 | 0.565 | 0.514–0.615 | 13.44 | 0.562 | 0.936 | 0.930 | 0.595 | 0.830 |
| Ours, single model (seed 0), frozen inference | 180/180 | 0.565 | 0.512–0.616 | 15.92 | 0.562 | 0.922 | 0.916 | 0.586 | 0.818 |
| Ablation of the frozen single model: prefix not trusted | 180/180 | 0.565 | 0.512–0.616 | 15.44 | 0.562 | 0.931 | 0.923 | 0.591 | 0.824 |
| Ablation of the frozen single model: resolutions 1 to 8 | 180/180 | 0.563 | 0.510–0.616 | 15.46 | 0.556 | 0.912 | 0.901 | 0.581 | 0.858 |
| The same ablation retrained on the current generator with the step budget of the frozen model (64,000 steps) | 180/180 | 0.546 | 0.498–0.593 | 13.57 | 0.519 | 0.922 | 0.898 | 0.559 | 0.803 |
| Ablation of the frozen single model: no training prefix: 16 random windows of the series as references (25th percentile), no calibration | 180/180 | 0.542 | 0.487–0.595 | 18.30 | 0.540 | 0.903 | 0.896 | 0.568 | 0.813 |
| Ablation of the frozen single model: base prior (no label margins, no frequent outliers) | 180/180 | 0.527 | 0.476–0.576 | 15.90 | 0.499 | 0.912 | 0.886 | 0.541 | 0.800 |
| Ablation of the frozen single model: two-valued channels scored | 180/180 | 0.497 | 0.446–0.547 | 15.32 | 0.488 | 0.924 | 0.915 | 0.538 | 0.806 |
| Ablation of the frozen single model: native resolution only | 180/180 | 0.422 | 0.368–0.475 | 21.39 | 0.425 | 0.799 | 0.790 | 0.466 | 0.815 |
| Moving variance (96) | 180/180 | 0.394 | 0.346–0.442 | 22.27 | 0.341 | 0.706 | 0.667 | 0.415 | 0.666 |
| Syntropic (prefix statistics + Time-RCD, per channel, mean over channels; reads the train split) | 180/180 | 0.384 | 0.334–0.436 | 22.74 | 0.347 | 0.768 | 0.733 | 0.404 | 0.480 |
| MOMENT (zero-shot, per channel, mean over channels) | 180/180 | 0.368 | 0.321–0.416 | 23.42 | 0.317 | 0.694 | 0.650 | 0.383 | 0.676 |
| Squared difference | 180/180 | 0.225 | 0.181–0.268 | 27.68 | 0.196 | 0.626 | 0.580 | 0.254 | 0.791 |
| TimesFM (zero-shot, per channel, mean over channels) | 180/180 | 0.223 | 0.181–0.263 | 27.27 | 0.218 | 0.661 | 0.617 | 0.255 | 0.753 |
| Random score | 180/180 | 0.096 | 0.073–0.122 | 29.10 | 0.051 | 0.579 | 0.500 | 0.094 | 0.710 |

## Reproduction check against TSB-AD's published per-series VUS-PR

| Detector | n | Ours | Published | Mean abs diff | Max abs diff | Pearson r |
|---|---|---|---|---|---|---|
| PCA | 10 | 0.973 | 0.954 | 0.022 | 0.034 | 1.000 |
| TSPulse (zero-shot) | 10 | 0.961 | 0.961 | 0.000 | 0.000 | -1.000 |

## Cost (detector run only, this machine)

| Detector | Total s | Mean s per series | Points per s | Peak GPU MB | Parallel workers |
|---|---|---|---|---|---|
| Ours P1, prefix reference, 6 scales | 4.5 | 0.45 | 171866 | 456 | [1] |
| Ours P1, 4 random references, 6 scales | 17.4 | 1.74 | 44426 | 457 | [1] |
| Ours P9c, 16 prefix references by minimum (random fallback: 25th percentile), both poolings | 118.4 | 11.84 | 6545 | 606 | [1] |
| Ours P9c, best inference, two-valued channels not scored | 119.7 | 11.97 | 6477 | 606 | [1] |
| Ours, mean of four models, frozen inference | 478.7 | 47.87 | 1619 | 637 | [1] |
| Ours, mean of three P9c seeds and the P12a model, best inference | 473.2 | 47.32 | 1638 | 637 | [1] |
| Ours, mean of three P9c seeds and the P12a model, two-valued channels not scored | 474.0 | 47.40 | 1635 | 637 | [1] |
| PCA | 364.8 | 36.48 | 2125 | – | [1] |
| Ours, one 14M model on the mixture prior, frozen inference | 245.6 | 24.56 | 3156 | 1100 | [1] |
| TSPulse (zero-shot) | 7205.8 | 720.58 | 108 | 6070 | [1] |
| Ours P6c, label margins always and up to 32, 4 random references, 6 scales | 17.9 | 1.79 | 43319 | 457 | [1] |
| Ours P9c, training seed 2, 4 random references, 6 scales | 17.4 | 1.74 | 44589 | 457 | [1] |
| Ours P9c, P7a prior and frequent outliers, 4 random references, 6 scales | 17.6 | 1.76 | 43993 | 457 | [1] |
| Ours P1, previous-window reference, 6 scales | 4.6 | 0.46 | 168624 | 456 | [1] |
| Ours P7a, label margins always and up to 128, 4 random references, 6 scales | 18.1 | 1.81 | 42917 | 457 | [1] |
| Ours P9c, training seed 1, 4 random references, 6 scales | 17.6 | 1.76 | 44145 | 457 | [1] |
| Ours P9c, 16 references by minimum, mean and extremum pooling, 6 scales | 499.3 | 49.93 | 1553 | 606 | [1] |
| Ours P1, no reference, 6 scales | 3.4 | 0.34 | 225130 | 221 | [1] |
| Post-evaluation variant: mean of four models, channels with fewer than 32 distinct values left out | 5199.7 | 28.89 | 3767 | 2594 | [1] |
| Ablation of the frozen single model: 14M-parameter model on the mixture prior | 2960.8 | 16.45 | 6616 | 2610 | [1] |
| Post-evaluation variant: single model (seed 0), channels with fewer than 32 distinct values left out | 1301.4 | 7.23 | 15052 | 2564 | [1] |
| Ours, mean of four models, frozen inference + prefix calibration + RMS over channels | 5953.2 | 33.07 | 3290 | 2594 | [1] |
| Ours, single model (intermittent-activity prior), frozen inference + prefix calibration + RMS over channels | 1552.9 | 8.63 | 12614 | 2564 | [1] |
| Ablation of the frozen single model: mean of three models (seeds 0, 1, 2) | 4428.5 | 24.60 | 4423 | 2584 | [1] |
| Ablation of the frozen single model: mean of two models (seeds 0, 1) | 2954.6 | 16.41 | 6630 | 2574 | [1] |
| Ablation of the frozen single model: mean pooling only | 878.9 | 4.88 | 22289 | 2564 | [1] |
| Ours, single model (seed 0), frozen inference + prefix calibration + RMS over channels | 1482.1 | 8.23 | 13217 | 2564 | [1] |
| Ours, single model (seed 1), frozen inference + prefix calibration + RMS over channels | 1477.6 | 8.21 | 13257 | 2564 | [1] |
| Ablation of the frozen single model: references combined by mean instead of minimum | 1496.7 | 8.32 | 13088 | 2564 | [1] |
| Ours, single model (seed 2), frozen inference + prefix calibration + RMS over channels | 1488.5 | 8.27 | 13160 | 2564 | [1] |
| Ablation of the frozen single model: no prefix calibration | 1476.1 | 8.20 | 13271 | 2564 | [1] |
| Ablation of the frozen single model: 4 prefix references | 394.5 | 2.19 | 49654 | 660 | [1] |
| Ablation of the frozen single model: mean over channels instead of RMS | 1478.5 | 8.21 | 13249 | 2564 | [1] |
| Ablation of the frozen single model: prior with label margins, without frequent outliers | 1478.8 | 8.22 | 13247 | 2564 | [1] |
| Ablation of the frozen single model: 1 prefix reference | 116.3 | 0.65 | 168394 | 512 | [1] |
| Ours, single model (seed 0), frozen inference | 1769.8 | 9.83 | 11068 | 2564 | [1] |
| Ablation of the frozen single model: prefix not trusted | 1543.4 | 8.57 | 12692 | 2564 | [1] |
| Ablation of the frozen single model: resolutions 1 to 8 | 1124.3 | 6.25 | 17423 | 2564 | [1] |
| The same ablation retrained on the current generator with the step budget of the frozen model (64,000 steps) | 1479.1 | 8.22 | 13244 | 2564 | [1] |
| Ablation of the frozen single model: no training prefix: 16 random windows of the series as references (25th percentile), no calibration | 1467.9 | 8.15 | 13345 | 3833 | [1] |
| Ablation of the frozen single model: base prior (no label margins, no frequent outliers) | 1476.7 | 8.20 | 13265 | 2564 | [1] |
| Ablation of the frozen single model: two-valued channels scored | 1988.8 | 11.05 | 9850 | 2772 | [1] |
| Ablation of the frozen single model: native resolution only | 280.8 | 1.56 | 69762 | 2564 | [1] |
| Moving variance (96) | 4.9 | 0.03 | 4009847 | – | [2, 3] |
| Syntropic (prefix statistics + Time-RCD, per channel, mean over channels; reads the train split) | 14669.9 | 81.50 | 1335 | 3167 | [1] |
| MOMENT (zero-shot, per channel, mean over channels) | 111851.6 | 621.40 | 175 | 489 | [1] |
| Squared difference | 1.9 | 0.01 | 10427508 | – | [2, 3] |
| TimesFM (zero-shot, per channel, mean over channels) | 93998.6 | 522.21 | 208 | 810 | [1] |
| Random score | 0.1 | 0.00 | 305160072 | – | [2, 3] |
