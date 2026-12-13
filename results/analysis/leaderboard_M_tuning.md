<!-- Rendered from leaderboard_M_tuning.json; regenerate, do not edit. -->

# TSB-AD-M tuning split (20 series, region: full)

Mean VUS-PR with 95% bootstrap interval over series; average rank over the 18 series shared by the detectors that cover the split. F1-family columns are oracle maxima over thresholds.

| Detector | n | VUS-PR | 95% CI | Avg rank | AUC-PR | VUS-ROC | AUC-ROC | Standard-F1 | PA-F1 |
|---|---|---|---|---|---|---|---|---|---|
| Post-evaluation variant: mean of four models, channels with fewer than 32 distinct values left out | 2/20 | 0.991 | 0.985–0.996 | – | 0.989 | 0.999 | 0.999 | 0.956 | 1.000 |
| Ours, single model (seed 2), frozen inference + prefix calibration + RMS over channels | 20/20 | 0.717 | 0.578–0.832 | 13.11 | 0.705 | 0.968 | 0.964 | 0.706 | 0.899 |
| Ablation of the frozen single model: mean of three models (seeds 0, 1, 2) | 20/20 | 0.714 | 0.572–0.833 | 12.67 | 0.703 | 0.966 | 0.963 | 0.709 | 0.881 |
| Ablation of the frozen single model: mean of two models (seeds 0, 1) | 20/20 | 0.708 | 0.569–0.826 | 14.50 | 0.698 | 0.965 | 0.961 | 0.703 | 0.872 |
| Ours, single model (seed 1), frozen inference + prefix calibration + RMS over channels | 20/20 | 0.705 | 0.563–0.825 | 17.28 | 0.698 | 0.962 | 0.959 | 0.697 | 0.859 |
| Ours, mean of four models, frozen inference + prefix calibration + RMS over channels | 20/20 | 0.705 | 0.567–0.823 | 12.11 | 0.695 | 0.968 | 0.963 | 0.697 | 0.884 |
| Post-evaluation variant: single model (seed 0), channels with fewer than 32 distinct values left out | 20/20 | 0.704 | 0.580–0.817 | 13.17 | 0.689 | 0.972 | 0.966 | 0.711 | 0.904 |
| Ablation of the frozen single model: references combined by mean instead of minimum | 20/20 | 0.685 | 0.544–0.811 | 14.25 | 0.672 | 0.965 | 0.958 | 0.688 | 0.886 |
| Ours, single model (seed 0), frozen inference + prefix calibration + RMS over channels | 20/20 | 0.684 | 0.542–0.809 | 14.61 | 0.672 | 0.963 | 0.957 | 0.688 | 0.873 |
| Ablation of the frozen single model: 4 prefix references | 20/20 | 0.683 | 0.542–0.805 | 15.61 | 0.669 | 0.962 | 0.954 | 0.678 | 0.890 |
| Ablation of the frozen single model: mean pooling only | 20/20 | 0.683 | 0.546–0.803 | 15.33 | 0.667 | 0.964 | 0.957 | 0.691 | 0.865 |
| Ours, mean of four models, frozen inference | 20/20 | 0.682 | 0.540–0.803 | 16.83 | 0.673 | 0.952 | 0.950 | 0.674 | 0.868 |
| Ours, mean of three P9c seeds and the P12a model, two-valued channels not scored | 20/20 | 0.679 | 0.537–0.801 | 18.00 | 0.672 | 0.950 | 0.948 | 0.673 | 0.868 |
| Ablation of the frozen single model: prefix not trusted | 20/20 | 0.676 | 0.530–0.803 | 17.72 | 0.668 | 0.960 | 0.954 | 0.684 | 0.869 |
| Ablation of the frozen single model: no prefix calibration | 20/20 | 0.676 | 0.530–0.804 | 16.83 | 0.666 | 0.956 | 0.951 | 0.684 | 0.877 |
| Ablation of the frozen single model: mean over channels instead of RMS | 20/20 | 0.675 | 0.536–0.798 | 16.92 | 0.661 | 0.966 | 0.961 | 0.679 | 0.865 |
| Ours, single model (seed 0), frozen inference | 20/20 | 0.659 | 0.516–0.787 | 19.19 | 0.649 | 0.951 | 0.948 | 0.663 | 0.873 |
| Ablation of the frozen single model: 14M-parameter model on the mixture prior | 20/20 | 0.656 | 0.508–0.793 | 16.92 | 0.639 | 0.959 | 0.949 | 0.645 | 0.860 |
| Ours P9c, best inference, two-valued channels not scored | 20/20 | 0.656 | 0.510–0.784 | 20.31 | 0.647 | 0.949 | 0.945 | 0.662 | 0.873 |
| Ours, one 14M model on the mixture prior, frozen inference | 20/20 | 0.651 | 0.494–0.794 | 16.92 | 0.634 | 0.946 | 0.938 | 0.637 | 0.836 |
| Ablation of the frozen single model: 1 prefix reference | 20/20 | 0.647 | 0.504–0.781 | 16.83 | 0.627 | 0.963 | 0.954 | 0.645 | 0.847 |
| Ablation of the frozen single model: resolutions 1 to 8 | 20/20 | 0.644 | 0.491–0.782 | 19.50 | 0.633 | 0.930 | 0.928 | 0.661 | 0.883 |
| The same ablation retrained on the current generator with the step budget of the frozen model (64,000 steps) | 20/20 | 0.644 | 0.512–0.768 | 16.83 | 0.558 | 0.953 | 0.897 | 0.585 | 0.805 |
| Ours, single model (intermittent-activity prior), frozen inference + prefix calibration + RMS over channels | 20/20 | 0.635 | 0.481–0.776 | 20.00 | 0.629 | 0.944 | 0.932 | 0.636 | 0.827 |
| Ablation of the frozen single model: prior with label margins, without frequent outliers | 20/20 | 0.633 | 0.489–0.766 | 17.83 | 0.563 | 0.948 | 0.898 | 0.599 | 0.773 |
| Ablation of the frozen single model: no training prefix: 16 random windows of the series as references (25th percentile), no calibration | 20/20 | 0.624 | 0.479–0.751 | 28.08 | 0.610 | 0.935 | 0.930 | 0.631 | 0.865 |
| Ablation of the frozen single model: base prior (no label margins, no frequent outliers) | 20/20 | 0.621 | 0.472–0.758 | 23.56 | 0.541 | 0.923 | 0.862 | 0.571 | 0.776 |
| Ours, mean of three P9c seeds and the P12a model, best inference | 20/20 | 0.614 | 0.458–0.758 | 21.83 | 0.607 | 0.926 | 0.917 | 0.627 | 0.829 |
| Ablation of the frozen single model: two-valued channels scored | 20/20 | 0.607 | 0.445–0.753 | 19.92 | 0.596 | 0.940 | 0.927 | 0.623 | 0.854 |
| PCA | 18/20 | 0.593 | 0.415–0.756 | 30.50 | 0.485 | 0.810 | 0.738 | 0.528 | 0.745 |
| Ours P9c, 16 prefix references by minimum (random fallback: 25th percentile), both poolings | 20/20 | 0.584 | 0.426–0.731 | 25.11 | 0.575 | 0.918 | 0.908 | 0.595 | 0.837 |
| Ours P9c, training seed 2, 4 random references, 6 scales | 20/20 | 0.566 | 0.417–0.706 | 28.78 | 0.555 | 0.908 | 0.901 | 0.579 | 0.829 |
| Ours P9c, training seed 1, 4 random references, 6 scales | 20/20 | 0.565 | 0.418–0.700 | 32.00 | 0.549 | 0.906 | 0.896 | 0.578 | 0.799 |
| Ours P7a, label margins always and up to 128, 4 random references, 6 scales | 20/20 | 0.553 | 0.395–0.702 | 29.17 | 0.504 | 0.882 | 0.849 | 0.528 | 0.686 |
| Ours P6c, label margins always and up to 32, 4 random references, 6 scales | 20/20 | 0.552 | 0.391–0.700 | 27.67 | 0.502 | 0.900 | 0.866 | 0.534 | 0.717 |
| Ours P9c, P7a prior and frequent outliers, 4 random references, 6 scales | 20/20 | 0.545 | 0.395–0.691 | 31.56 | 0.526 | 0.903 | 0.892 | 0.549 | 0.817 |
| Ours P9c, 16 references by minimum, mean and extremum pooling, 6 scales | 20/20 | 0.541 | 0.391–0.683 | 31.94 | 0.523 | 0.905 | 0.891 | 0.555 | 0.830 |
| Moving variance (96) | 20/20 | 0.531 | 0.354–0.694 | 32.00 | 0.430 | 0.744 | 0.678 | 0.472 | 0.762 |
| Ours P1, previous-window reference, 6 scales | 20/20 | 0.517 | 0.366–0.661 | 37.00 | 0.464 | 0.877 | 0.823 | 0.497 | 0.703 |
| Ours P1, 4 random references, 6 scales | 20/20 | 0.511 | 0.358–0.667 | 31.28 | 0.456 | 0.888 | 0.842 | 0.498 | 0.714 |
| Ours P1, prefix reference, 6 scales | 20/20 | 0.499 | 0.333–0.663 | 30.17 | 0.442 | 0.886 | 0.832 | 0.477 | 0.701 |
| Ours P1, no reference, 6 scales | 20/20 | 0.497 | 0.351–0.637 | 35.06 | 0.442 | 0.855 | 0.810 | 0.470 | 0.731 |
| TSPulse (zero-shot) | 19/20 | 0.480 | 0.306–0.652 | 33.39 | 0.350 | 0.747 | 0.671 | 0.406 | 0.827 |
| Time-RCD (zero-shot, multivariate checkpoint) | 9/20 | 0.450 | 0.253–0.670 | – | 0.248 | 0.861 | 0.757 | 0.325 | 0.559 |
| Ablation of the frozen single model: native resolution only | 20/20 | 0.446 | 0.282–0.607 | 30.11 | 0.453 | 0.831 | 0.836 | 0.492 | 0.831 |
| Squared difference | 20/20 | 0.254 | 0.119–0.400 | 39.83 | 0.196 | 0.657 | 0.603 | 0.253 | 0.809 |
| Random score | 20/20 | 0.155 | 0.057–0.292 | 42.78 | 0.060 | 0.606 | 0.500 | 0.108 | 0.712 |

## Cost (detector run only, this machine)

| Detector | Total s | Mean s per series | Points per s | Peak GPU MB | Parallel workers |
|---|---|---|---|---|---|
| Post-evaluation variant: mean of four models, channels with fewer than 32 distinct values left out | 83.0 | 41.52 | 2074 | 629 | [1] |
| Ours, single model (seed 2), frozen inference + prefix calibration + RMS over channels | 183.0 | 9.15 | 10728 | 903 | [1] |
| Ablation of the frozen single model: mean of three models (seeds 0, 1, 2) | 547.1 | 27.35 | 3589 | 924 | [1] |
| Ablation of the frozen single model: mean of two models (seeds 0, 1) | 367.8 | 18.39 | 5339 | 914 | [1] |
| Ours, single model (seed 1), frozen inference + prefix calibration + RMS over channels | 180.9 | 9.05 | 10850 | 903 | [1] |
| Ours, mean of four models, frozen inference + prefix calibration + RMS over channels | 729.9 | 36.50 | 2690 | 934 | [1] |
| Post-evaluation variant: single model (seed 0), channels with fewer than 32 distinct values left out | 173.9 | 8.70 | 11287 | 877 | [1] |
| Ablation of the frozen single model: references combined by mean instead of minimum | 180.6 | 9.03 | 10869 | 853 | [1] |
| Ours, single model (seed 0), frozen inference + prefix calibration + RMS over channels | 182.5 | 9.12 | 10758 | 903 | [1] |
| Ablation of the frozen single model: 4 prefix references | 48.8 | 2.44 | 40257 | 551 | [1] |
| Ablation of the frozen single model: mean pooling only | 107.9 | 5.40 | 18191 | 903 | [1] |
| Ours, mean of four models, frozen inference | 1805.3 | 90.27 | 1087 | 957 | [1] |
| Ours, mean of three P9c seeds and the P12a model, two-valued channels not scored | 760.2 | 38.01 | 2582 | 957 | [1] |
| Ablation of the frozen single model: prefix not trusted | 182.2 | 9.11 | 10775 | 903 | [1] |
| Ablation of the frozen single model: no prefix calibration | 184.0 | 9.20 | 10670 | 903 | [1] |
| Ablation of the frozen single model: mean over channels instead of RMS | 181.2 | 9.06 | 10837 | 903 | [1] |
| Ours, single model (seed 0), frozen inference | 611.9 | 30.60 | 3208 | 926 | [1] |
| Ablation of the frozen single model: 14M-parameter model on the mixture prior | 364.4 | 18.22 | 5388 | 1308 | [1] |
| Ours P9c, best inference, two-valued channels not scored | 188.0 | 9.40 | 10445 | 926 | [1] |
| Ours, one 14M model on the mixture prior, frozen inference | 368.7 | 18.44 | 5325 | 1308 | [1] |
| Ablation of the frozen single model: 1 prefix reference | 15.1 | 0.75 | 130083 | 486 | [1] |
| Ablation of the frozen single model: resolutions 1 to 8 | 130.8 | 6.54 | 15015 | 903 | [1] |
| The same ablation retrained on the current generator with the step budget of the frozen model (64,000 steps) | 183.9 | 9.20 | 10673 | 903 | [1] |
| Ours, single model (intermittent-activity prior), frozen inference + prefix calibration + RMS over channels | 182.1 | 9.10 | 10783 | 903 | [1] |
| Ablation of the frozen single model: prior with label margins, without frequent outliers | 191.2 | 9.56 | 10268 | 903 | [1] |
| Ablation of the frozen single model: no training prefix: 16 random windows of the series as references (25th percentile), no calibration | 180.9 | 9.05 | 10852 | 2036 | [1] |
| Ablation of the frozen single model: base prior (no label margins, no frequent outliers) | 191.0 | 9.55 | 10278 | 903 | [1] |
| Ours, mean of three P9c seeds and the P12a model, best inference | 992.8 | 49.64 | 1977 | 1007 | [1] |
| Ablation of the frozen single model: two-valued channels scored | 243.0 | 12.15 | 8078 | 958 | [1] |
| PCA | 281.3 | 15.63 | 5458 | – | [1, 2, 3] |
| Ours P9c, 16 prefix references by minimum (random fallback: 25th percentile), both poolings | 247.0 | 12.35 | 7948 | 976 | [1] |
| Ours P9c, training seed 2, 4 random references, 6 scales | 36.8 | 1.84 | 53402 | 470 | [1] |
| Ours P9c, training seed 1, 4 random references, 6 scales | 36.7 | 1.83 | 53498 | 470 | [1] |
| Ours P7a, label margins always and up to 128, 4 random references, 6 scales | 37.9 | 1.90 | 51753 | 470 | [1] |
| Ours P6c, label margins always and up to 32, 4 random references, 6 scales | 37.7 | 1.89 | 52066 | 470 | [1] |
| Ours P9c, P7a prior and frequent outliers, 4 random references, 6 scales | 36.9 | 1.84 | 53207 | 470 | [1] |
| Ours P9c, 16 references by minimum, mean and extremum pooling, 6 scales | 908.0 | 45.40 | 2162 | 976 | [1] |
| Moving variance (96) | 0.7 | 0.04 | 2640517 | – | [3] |
| Ours P1, previous-window reference, 6 scales | 10.1 | 0.50 | 195236 | 466 | [1] |
| Ours P1, 4 random references, 6 scales | 36.6 | 1.83 | 53666 | 470 | [1] |
| Ours P1, prefix reference, 6 scales | 10.0 | 0.50 | 197037 | 466 | [1] |
| Ours P1, no reference, 6 scales | 8.1 | 0.41 | 242247 | 226 | [1] |
| TSPulse (zero-shot) | 7820.0 | 411.58 | 247 | 10768 | [1] |
| Time-RCD (zero-shot, multivariate checkpoint) | 6.6 | 0.73 | 134025 | 6657 | [1] |
| Ablation of the frozen single model: native resolution only | 34.2 | 1.71 | 57373 | 903 | [1] |
| Squared difference | 0.4 | 0.02 | 4878726 | – | [3] |
| Random score | 0.0 | 0.00 | 268826235 | – | [3] |
