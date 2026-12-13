<!-- Rendered from leaderboard_U_spare.json; regenerate, do not edit. -->

# TSB-AD-U spare split (472 series, region: full)

Mean VUS-PR with 95% bootstrap interval over series; average rank over the 472 series shared by the detectors that cover the split. F1-family columns are oracle maxima over thresholds.

| Detector | n | VUS-PR | 95% CI | Avg rank | AUC-PR | VUS-ROC | AUC-ROC | Standard-F1 | PA-F1 |
|---|---|---|---|---|---|---|---|---|---|
| Ours, mean of four models, frozen inference | 472/472 | 0.738 | 0.709–0.766 | 23.90 | 0.775 | 0.986 | 0.985 | 0.791 | 0.897 |
| Ours, mean of four models, frozen inference + prefix calibration + RMS over channels | 472/472 | 0.735 | 0.706–0.764 | 24.50 | 0.773 | 0.986 | 0.984 | 0.789 | 0.894 |
| Ablation of the frozen single model: 14M-parameter model on the mixture prior | 472/472 | 0.730 | 0.703–0.758 | 28.88 | 0.745 | 0.984 | 0.981 | 0.777 | 0.871 |
| Ours, one 14M model on the mixture prior, frozen inference | 472/472 | 0.730 | 0.703–0.757 | 28.60 | 0.745 | 0.985 | 0.982 | 0.777 | 0.872 |
| Ours, mean of three P9c seeds and the P12a model, best inference | 472/472 | 0.729 | 0.699–0.759 | 25.21 | 0.766 | 0.984 | 0.982 | 0.781 | 0.890 |
| Ablation of the frozen single model: mean of three models (seeds 0, 1, 2) | 472/472 | 0.729 | 0.699–0.758 | 25.70 | 0.767 | 0.986 | 0.984 | 0.782 | 0.888 |
| Ours P14c (14M), prefix references by minimum, fallback 25th percentile, both poolings | 472/472 | 0.725 | 0.695–0.754 | 24.12 | 0.775 | 0.987 | 0.986 | 0.792 | 0.899 |
| Ours, single model (seed 2), frozen inference + prefix calibration + RMS over channels | 472/472 | 0.724 | 0.695–0.753 | 26.64 | 0.761 | 0.984 | 0.982 | 0.777 | 0.886 |
| Ours, single model (seed 0), frozen inference | 472/472 | 0.724 | 0.694–0.753 | 26.56 | 0.762 | 0.983 | 0.981 | 0.776 | 0.879 |
| Ours, single model (seed 0), frozen inference with nearest prefix windows as references | 472/472 | 0.723 | 0.693–0.753 | 26.75 | 0.761 | 0.983 | 0.981 | 0.777 | 0.882 |
| Ablation of the frozen single model: mean of two models (seeds 0, 1) | 472/472 | 0.722 | 0.693–0.752 | 27.17 | 0.760 | 0.984 | 0.982 | 0.776 | 0.883 |
| Ours P9c, 16 prefix references by minimum (random fallback: minimum), both poolings | 472/472 | 0.722 | 0.693–0.751 | 28.18 | 0.758 | 0.981 | 0.978 | 0.773 | 0.880 |
| Ours, single model (seed 0), frozen inference + prefix calibration + RMS over channels | 472/472 | 0.721 | 0.692–0.751 | 27.40 | 0.760 | 0.983 | 0.980 | 0.775 | 0.878 |
| Ablation of the frozen single model: two-valued channels scored | 472/472 | 0.721 | 0.692–0.751 | 27.40 | 0.760 | 0.983 | 0.980 | 0.775 | 0.878 |
| Ours, mean of three training seeds (P9c prior), best inference | 472/472 | 0.720 | 0.689–0.750 | 26.62 | 0.758 | 0.983 | 0.981 | 0.773 | 0.881 |
| Ablation of the frozen single model: 4 prefix references | 472/472 | 0.718 | 0.688–0.747 | 29.69 | 0.752 | 0.982 | 0.980 | 0.769 | 0.877 |
| Ours P9c, 16 references by minimum, mean and extremum pooling, 6 scales | 472/472 | 0.717 | 0.688–0.747 | 29.12 | 0.752 | 0.981 | 0.978 | 0.771 | 0.881 |
| Ours P9c seed 2, 16 references by minimum, mean and extremum pooling, 6 scales | 472/472 | 0.716 | 0.686–0.746 | 27.82 | 0.755 | 0.982 | 0.980 | 0.772 | 0.888 |
| Ours P9c, 16 prefix references by minimum (random fallback: 25th percentile), both poolings | 472/472 | 0.714 | 0.684–0.744 | 28.16 | 0.752 | 0.981 | 0.978 | 0.767 | 0.873 |
| Ours, single model (intermittent-activity prior), frozen inference + prefix calibration + RMS over channels | 472/472 | 0.713 | 0.684–0.742 | 30.81 | 0.726 | 0.978 | 0.973 | 0.752 | 0.858 |
| Ours P9c seed 2, prefix references by minimum, fallback 25th percentile, both poolings | 472/472 | 0.713 | 0.682–0.743 | 27.38 | 0.751 | 0.982 | 0.981 | 0.768 | 0.876 |
| Ours, single model (seed 1), frozen inference + prefix calibration + RMS over channels | 472/472 | 0.713 | 0.683–0.743 | 28.87 | 0.749 | 0.983 | 0.980 | 0.765 | 0.877 |
| Ours P9c seed 1, 16 references by minimum, mean and extremum pooling, 6 scales | 472/472 | 0.713 | 0.682–0.743 | 29.68 | 0.746 | 0.982 | 0.978 | 0.766 | 0.875 |
| Ablation of the frozen single model: references combined by mean instead of minimum | 472/472 | 0.713 | 0.683–0.742 | 29.79 | 0.751 | 0.981 | 0.979 | 0.767 | 0.878 |
| Ours P9c, 16 prefix references by minimum (random fallback: mean), both poolings | 472/472 | 0.712 | 0.681–0.742 | 28.03 | 0.751 | 0.979 | 0.977 | 0.766 | 0.872 |
| Ours P9c, 10th percentile over 16 references, mean and extremum pooling, 6 scales | 472/472 | 0.712 | 0.681–0.742 | 30.03 | 0.749 | 0.980 | 0.978 | 0.768 | 0.878 |
| Ablation of the frozen single model: resolutions 1 to 8 | 472/472 | 0.711 | 0.680–0.741 | 29.59 | 0.746 | 0.977 | 0.974 | 0.763 | 0.876 |
| Ours P9c seed 1, 10th percentile over 16 references, mean and extremum pooling, 6 scales | 472/472 | 0.711 | 0.680–0.743 | 29.86 | 0.747 | 0.981 | 0.979 | 0.764 | 0.874 |
| Ablation of the frozen single model: prefix not trusted | 472/472 | 0.711 | 0.681–0.742 | 29.24 | 0.750 | 0.980 | 0.977 | 0.766 | 0.873 |
| Ours P9c seed 2, 10th percentile over 16 references, mean and extremum pooling, 6 scales | 472/472 | 0.710 | 0.679–0.741 | 28.44 | 0.749 | 0.982 | 0.980 | 0.767 | 0.882 |
| Ours P12a (with intermittent activity), prefix references by minimum, fallback 25th percentile, both poolings | 472/472 | 0.709 | 0.679–0.738 | 31.25 | 0.719 | 0.978 | 0.973 | 0.745 | 0.854 |
| Ours P9c seed 1, prefix references by minimum, fallback 25th percentile, both poolings | 472/472 | 0.706 | 0.675–0.736 | 29.64 | 0.742 | 0.981 | 0.979 | 0.758 | 0.870 |
| Ablation of the frozen single model: no training prefix: 16 random windows of the series as references (25th percentile), no calibration | 472/472 | 0.700 | 0.669–0.730 | 31.06 | 0.739 | 0.979 | 0.977 | 0.757 | 0.869 |
| Ours P9c, 25th percentile over 16 references, mean and extremum pooling, 6 scales | 472/472 | 0.700 | 0.669–0.730 | 31.07 | 0.739 | 0.979 | 0.977 | 0.757 | 0.869 |
| Ablation of the frozen single model: mean pooling only | 472/472 | 0.698 | 0.667–0.727 | 32.93 | 0.730 | 0.981 | 0.978 | 0.751 | 0.850 |
| Ours P9c, mean and extremum-preserving pooling, 4 random references, 6 scales | 472/472 | 0.697 | 0.666–0.728 | 32.01 | 0.736 | 0.979 | 0.977 | 0.754 | 0.864 |
| Ours P9c, 32 random references combined by minimum, 6 scales | 472/472 | 0.696 | 0.665–0.726 | 33.95 | 0.727 | 0.980 | 0.977 | 0.751 | 0.859 |
| Ablation of the frozen single model: 1 prefix reference | 472/472 | 0.694 | 0.662–0.724 | 33.18 | 0.729 | 0.975 | 0.973 | 0.747 | 0.852 |
| Ours P9c, 16 random references combined by minimum, 6 scales | 472/472 | 0.691 | 0.661–0.722 | 34.17 | 0.720 | 0.980 | 0.977 | 0.748 | 0.854 |
| Ours P9c, extremum-preserving pooling, 4 random references, 6 scales | 472/472 | 0.689 | 0.658–0.719 | 33.23 | 0.716 | 0.977 | 0.974 | 0.740 | 0.855 |
| Syntropic (prefix statistics + Time-RCD) | 472/472 | 0.683 | 0.653–0.712 | 35.07 | 0.693 | 0.968 | 0.958 | 0.723 | 0.829 |
| Ours P9c, 4 random references combined by minimum, 6 scales | 472/472 | 0.682 | 0.651–0.714 | 35.26 | 0.709 | 0.979 | 0.976 | 0.734 | 0.837 |
| Ours P14c, P14a prior with the 14M model, 4 random references, 6 scales | 472/472 | 0.679 | 0.647–0.710 | 32.47 | 0.717 | 0.982 | 0.980 | 0.741 | 0.839 |
| Ours P14b, margins 1-128 and outliers in 30% of series, 4 random references, 6 scales | 472/472 | 0.676 | 0.644–0.709 | 35.38 | 0.706 | 0.979 | 0.976 | 0.729 | 0.833 |
| Ours P9c, 16 random references, 6 scales | 472/472 | 0.672 | 0.639–0.705 | 35.72 | 0.699 | 0.977 | 0.975 | 0.724 | 0.826 |
| Ours P9c, P7a prior and frequent outliers, 4 random references, 6 scales | 472/472 | 0.670 | 0.638–0.703 | 36.43 | 0.693 | 0.977 | 0.974 | 0.719 | 0.819 |
| The same ablation retrained on the current generator with the step budget of the frozen model (64,000 steps) | 472/472 | 0.670 | 0.639–0.699 | 36.52 | 0.676 | 0.972 | 0.965 | 0.703 | 0.812 |
| Ours P14a, margins 1-32 and frequent outliers, 4 random references, 6 scales | 472/472 | 0.668 | 0.636–0.701 | 36.30 | 0.695 | 0.980 | 0.978 | 0.717 | 0.826 |
| Ours P9c, training seed 2, 4 random references, 6 scales | 472/472 | 0.668 | 0.635–0.701 | 35.82 | 0.691 | 0.978 | 0.976 | 0.714 | 0.822 |
| Ours P9c, training seed 1, 4 random references, 6 scales | 472/472 | 0.665 | 0.632–0.698 | 37.36 | 0.696 | 0.977 | 0.974 | 0.720 | 0.819 |
| Ablation of the frozen single model: base prior (no label margins, no frequent outliers) | 472/472 | 0.657 | 0.625–0.687 | 38.61 | 0.653 | 0.969 | 0.960 | 0.684 | 0.803 |
| Ablation of the frozen single model: native resolution only | 472/472 | 0.655 | 0.623–0.688 | 38.61 | 0.690 | 0.941 | 0.939 | 0.711 | 0.843 |
| Ours P12a, candidate prior (margins, outliers, fast intermittent activity), one reference window, 4 random draws, 6 scales | 472/472 | 0.652 | 0.620–0.684 | 39.30 | 0.660 | 0.972 | 0.968 | 0.695 | 0.798 |
| Ablation of the frozen single model: prior with label margins, without frequent outliers | 472/472 | 0.648 | 0.620–0.676 | 39.17 | 0.539 | 0.963 | 0.956 | 0.581 | 0.650 |
| Ours P12b, candidate prior, three reference windows read jointly, 4 random draws, 6 scales | 472/472 | 0.643 | 0.611–0.677 | 39.37 | 0.662 | 0.971 | 0.967 | 0.696 | 0.794 |
| Ours P10b, P7a prior, 14M-parameter model, learning rate 3e-4, 4 random references, 6 scales | 472/472 | 0.626 | 0.596–0.655 | 41.78 | 0.534 | 0.967 | 0.960 | 0.577 | 0.621 |
| Ours P6c, label margins always and up to 32, 4 random references, 6 scales | 472/472 | 0.625 | 0.594–0.656 | 41.03 | 0.534 | 0.967 | 0.959 | 0.576 | 0.636 |
| Ours P8b, P7a prior, 60-minute training, 4 random references, 6 scales | 472/472 | 0.615 | 0.584–0.644 | 42.34 | 0.527 | 0.965 | 0.957 | 0.570 | 0.618 |
| Ours P5a, label margins, 4 random references, 6 scales | 472/472 | 0.614 | 0.581–0.646 | 41.59 | 0.580 | 0.968 | 0.960 | 0.612 | 0.723 |
| Ours P7a, training seed 1, 4 random references, 6 scales | 472/472 | 0.611 | 0.580–0.641 | 43.29 | 0.516 | 0.965 | 0.957 | 0.560 | 0.615 |
| Ours P7a, label margins always and up to 128, 4 random references, 6 scales | 472/472 | 0.600 | 0.569–0.631 | 43.93 | 0.492 | 0.958 | 0.951 | 0.540 | 0.610 |
| Ours P1, 4 random references, 6 scales | 472/472 | 0.581 | 0.546–0.613 | 46.14 | 0.565 | 0.959 | 0.946 | 0.604 | 0.742 |
| Time-RCD (zero-shot) | 472/472 | 0.570 | 0.535–0.605 | 41.10 | 0.610 | 0.947 | 0.929 | 0.637 | 0.748 |
| Ours P9a, P7a prior and piecewise-constant levels, 4 random references, 6 scales | 472/472 | 0.536 | 0.505–0.566 | 47.72 | 0.457 | 0.937 | 0.928 | 0.504 | 0.568 |
| Ours P11a, P7a prior and fast intermittent activity, 4 random references, 6 scales | 472/472 | 0.516 | 0.485–0.546 | 48.08 | 0.433 | 0.940 | 0.931 | 0.497 | 0.565 |

## Cost (detector run only, this machine)

| Detector | Total s | Mean s per series | Points per s | Peak GPU MB | Parallel workers |
|---|---|---|---|---|---|
| Ours, mean of four models, frozen inference | 1762.0 | 3.73 | 7574 | 555 | [1] |
| Ours, mean of four models, frozen inference + prefix calibration + RMS over channels | 516.4 | 1.09 | 25844 | 555 | [1] |
| Ablation of the frozen single model: 14M-parameter model on the mixture prior | 233.5 | 0.49 | 57141 | 1024 | [1] |
| Ours, one 14M model on the mixture prior, frozen inference | 344.6 | 0.73 | 38729 | 1024 | [1] |
| Ours, mean of three P9c seeds and the P12a model, best inference | 530.7 | 1.12 | 25147 | 555 | [1] |
| Ablation of the frozen single model: mean of three models (seeds 0, 1, 2) | 387.7 | 0.82 | 34420 | 544 | [1] |
| Ours P14c (14M), prefix references by minimum, fallback 25th percentile, both poolings | 236.7 | 0.50 | 56369 | 1024 | [1] |
| Ours, single model (seed 2), frozen inference + prefix calibration + RMS over channels | 129.9 | 0.28 | 102701 | 524 | [1] |
| Ours, single model (seed 0), frozen inference | 439.4 | 0.93 | 30371 | 524 | [1] |
| Ours, single model (seed 0), frozen inference with nearest prefix windows as references | 183.5 | 0.39 | 72728 | 524 | [1] |
| Ablation of the frozen single model: mean of two models (seeds 0, 1) | 254.1 | 0.54 | 52527 | 534 | [1] |
| Ours P9c, 16 prefix references by minimum (random fallback: minimum), both poolings | 129.7 | 0.27 | 102899 | 524 | [1] |
| Ours, single model (seed 0), frozen inference + prefix calibration + RMS over channels | 129.3 | 0.27 | 103175 | 524 | [1] |
| Ablation of the frozen single model: two-valued channels scored | 127.8 | 0.27 | 104426 | 524 | [1] |
| Ours, mean of three training seeds (P9c prior), best inference | 392.3 | 0.83 | 34015 | 545 | [1] |
| Ablation of the frozen single model: 4 prefix references | 36.5 | 0.08 | 365233 | 482 | [1] |
| Ours P9c, 16 references by minimum, mean and extremum pooling, 6 scales | 145.5 | 0.31 | 91745 | 524 | [1] |
| Ours P9c seed 2, 16 references by minimum, mean and extremum pooling, 6 scales | 438.3 | 0.93 | 30444 | 524 | [1] |
| Ours P9c, 16 prefix references by minimum (random fallback: 25th percentile), both poolings | 134.3 | 0.28 | 99361 | 524 | [1] |
| Ours, single model (intermittent-activity prior), frozen inference + prefix calibration + RMS over channels | 136.0 | 0.29 | 98131 | 524 | [1] |
| Ours P9c seed 2, prefix references by minimum, fallback 25th percentile, both poolings | 131.2 | 0.28 | 101749 | 524 | [1] |
| Ours, single model (seed 1), frozen inference + prefix calibration + RMS over channels | 127.5 | 0.27 | 104630 | 524 | [1] |
| Ours P9c seed 1, 16 references by minimum, mean and extremum pooling, 6 scales | 438.1 | 0.93 | 30464 | 524 | [1] |
| Ablation of the frozen single model: references combined by mean instead of minimum | 127.6 | 0.27 | 104560 | 524 | [1] |
| Ours P9c, 16 prefix references by minimum (random fallback: mean), both poolings | 132.7 | 0.28 | 100542 | 524 | [1] |
| Ours P9c, 10th percentile over 16 references, mean and extremum pooling, 6 scales | 199.0 | 0.42 | 67064 | 524 | [1] |
| Ablation of the frozen single model: resolutions 1 to 8 | 100.8 | 0.21 | 132399 | 524 | [1] |
| Ours P9c seed 1, 10th percentile over 16 references, mean and extremum pooling, 6 scales | 143.5 | 0.30 | 92983 | 524 | [1] |
| Ablation of the frozen single model: prefix not trusted | 128.8 | 0.27 | 103586 | 524 | [1] |
| Ours P9c seed 2, 10th percentile over 16 references, mean and extremum pooling, 6 scales | 146.2 | 0.31 | 91308 | 524 | [1] |
| Ours P12a (with intermittent activity), prefix references by minimum, fallback 25th percentile, both poolings | 131.5 | 0.28 | 101491 | 524 | [1] |
| Ours P9c seed 1, prefix references by minimum, fallback 25th percentile, both poolings | 131.9 | 0.28 | 101193 | 524 | [1] |
| Ablation of the frozen single model: no training prefix: 16 random windows of the series as references (25th percentile), no calibration | 127.7 | 0.27 | 104494 | 524 | [1] |
| Ours P9c, 25th percentile over 16 references, mean and extremum pooling, 6 scales | 443.1 | 0.94 | 30115 | 524 | [1] |
| Ablation of the frozen single model: mean pooling only | 78.2 | 0.17 | 170710 | 524 | [1] |
| Ours P9c, mean and extremum-preserving pooling, 4 random references, 6 scales | 111.6 | 0.24 | 119613 | 482 | [1] |
| Ours P9c, 32 random references combined by minimum, 6 scales | 460.3 | 0.98 | 28989 | 579 | [1] |
| Ablation of the frozen single model: 1 prefix reference | 11.4 | 0.02 | 1166206 | 472 | [1] |
| Ours P9c, 16 random references combined by minimum, 6 scales | 235.6 | 0.50 | 56643 | 524 | [1] |
| Ours P9c, extremum-preserving pooling, 4 random references, 6 scales | 69.0 | 0.15 | 193482 | 482 | [1] |
| Syntropic (prefix statistics + Time-RCD) | 341.2 | 0.72 | 39109 | 4264 | [1] |
| Ours P9c, 4 random references combined by minimum, 6 scales | 68.6 | 0.15 | 194645 | 482 | [1] |
| Ours P14c, P14a prior with the 14M model, 4 random references, 6 scales | 39.7 | 0.08 | 336498 | 982 | [1] |
| Ours P14b, margins 1-128 and outliers in 30% of series, 4 random references, 6 scales | 30.4 | 0.06 | 439244 | 482 | [1] |
| Ours P9c, 16 random references, 6 scales | 247.7 | 0.52 | 53881 | 524 | [1] |
| Ours P9c, P7a prior and frequent outliers, 4 random references, 6 scales | 20.8 | 0.04 | 640670 | 482 | [1] |
| The same ablation retrained on the current generator with the step budget of the frozen model (64,000 steps) | 127.4 | 0.27 | 104768 | 524 | [1] |
| Ours P14a, margins 1-32 and frequent outliers, 4 random references, 6 scales | 24.7 | 0.05 | 539874 | 482 | [1] |
| Ours P9c, training seed 2, 4 random references, 6 scales | 21.0 | 0.04 | 635149 | 482 | [1] |
| Ours P9c, training seed 1, 4 random references, 6 scales | 20.9 | 0.04 | 638586 | 482 | [1] |
| Ablation of the frozen single model: base prior (no label margins, no frequent outliers) | 128.0 | 0.27 | 104288 | 524 | [1] |
| Ablation of the frozen single model: native resolution only | 27.3 | 0.06 | 489274 | 524 | [1] |
| Ours P12a, candidate prior (margins, outliers, fast intermittent activity), one reference window, 4 random draws, 6 scales | 20.8 | 0.04 | 640059 | 482 | [1] |
| Ablation of the frozen single model: prior with label margins, without frequent outliers | 128.3 | 0.27 | 103984 | 524 | [1] |
| Ours P12b, candidate prior, three reference windows read jointly, 4 random draws, 6 scales | 28.5 | 0.06 | 467727 | 916 | [1] |
| Ours P10b, P7a prior, 14M-parameter model, learning rate 3e-4, 4 random references, 6 scales | 38.7 | 0.08 | 345022 | 982 | [1] |
| Ours P6c, label margins always and up to 32, 4 random references, 6 scales | 21.0 | 0.04 | 634199 | 482 | [1] |
| Ours P8b, P7a prior, 60-minute training, 4 random references, 6 scales | 20.8 | 0.04 | 640941 | 482 | [1] |
| Ours P5a, label margins, 4 random references, 6 scales | 20.8 | 0.04 | 642093 | 482 | [1] |
| Ours P7a, training seed 1, 4 random references, 6 scales | 21.0 | 0.04 | 635967 | 482 | [1] |
| Ours P7a, label margins always and up to 128, 4 random references, 6 scales | 21.1 | 0.04 | 631757 | 482 | [1] |
| Ours P1, 4 random references, 6 scales | 21.2 | 0.04 | 629946 | 482 | [1] |
| Time-RCD (zero-shot) | 244.6 | 0.52 | 54548 | 4264 | [1] |
| Ours P9a, P7a prior and piecewise-constant levels, 4 random references, 6 scales | 20.8 | 0.04 | 641522 | 482 | [1] |
| Ours P11a, P7a prior and fast intermittent activity, 4 random references, 6 scales | 21.9 | 0.05 | 610170 | 482 | [1] |
