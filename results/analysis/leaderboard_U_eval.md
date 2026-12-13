<!-- Rendered from leaderboard_U_eval.json; regenerate, do not edit. -->

# TSB-AD-U eval split (350 series, region: full)

Mean VUS-PR with 95% bootstrap interval over series; average rank over the 339 series shared by the detectors that cover the split. F1-family columns are oracle maxima over thresholds.

| Detector | n | VUS-PR | 95% CI | Avg rank | AUC-PR | VUS-ROC | AUC-ROC | Standard-F1 | PA-F1 |
|---|---|---|---|---|---|---|---|---|---|
| Syntropic (prefix statistics + Time-RCD) | 2/350 | 0.998 | 0.998–0.998 | – | 0.998 | 1.000 | 1.000 | 0.986 | 1.000 |
| Ours P10a, P7a prior, 14M-parameter model, learning rate 1e-3 (did not train), 4 random references, 6 scales | 2/350 | 0.988 | 0.988–0.988 | – | 0.987 | 0.999 | 0.999 | 0.982 | 0.999 |
| Ours P2, prefix reference, 6 scales | 2/350 | 0.984 | 0.984–0.984 | – | 0.983 | 0.986 | 0.986 | 0.985 | 1.000 |
| Ours P4, synthetic only, 4 random references, 6 scales | 2/350 | 0.938 | 0.938–0.938 | – | 0.934 | 0.994 | 0.994 | 0.937 | 0.989 |
| Ours P1, prefix reference, 6 scales | 2/350 | 0.923 | 0.923–0.923 | – | 0.923 | 0.991 | 0.991 | 0.934 | 0.994 |
| Ours, mean of four models, frozen inference | 2/350 | 0.922 | 0.922–0.922 | – | 0.922 | 0.993 | 0.993 | 0.914 | 0.998 |
| Ours, single model (seed 0), frozen inference with nearest prefix windows as references | 2/350 | 0.922 | 0.922–0.922 | – | 0.921 | 0.993 | 0.993 | 0.917 | 1.000 |
| Ours P14c (14M), prefix references by minimum, fallback 25th percentile, both poolings | 2/350 | 0.919 | 0.919–0.919 | – | 0.917 | 0.993 | 0.993 | 0.920 | 0.996 |
| Ours P5a, label margins, 4 random references, 6 scales | 2/350 | 0.912 | 0.912–0.912 | – | 0.908 | 0.992 | 0.992 | 0.920 | 0.996 |
| Ours P3b, 3 context windows, wider prior, 6 scales | 2/350 | 0.911 | 0.911–0.911 | – | 0.891 | 0.992 | 0.993 | 0.940 | 0.976 |
| Ours P9c seed 2, prefix references by minimum, fallback 25th percentile, both poolings | 2/350 | 0.900 | 0.900–0.900 | – | 0.897 | 0.990 | 0.990 | 0.889 | 0.997 |
| Ours P1, 4 random references, 6 scales | 2/350 | 0.896 | 0.896–0.896 | – | 0.891 | 0.988 | 0.988 | 0.880 | 0.991 |
| Ours, one 14M model on the mixture prior, frozen inference | 2/350 | 0.894 | 0.894–0.894 | – | 0.895 | 0.990 | 0.990 | 0.886 | 1.000 |
| Ours P7c, label margins always and up to 32, frequent outliers, 4 random references, 6 scales | 2/350 | 0.882 | 0.882–0.882 | – | 0.878 | 0.990 | 0.990 | 0.910 | 0.997 |
| Ours P6b, label margins up to 32, 4 random references, 6 scales | 2/350 | 0.880 | 0.880–0.880 | – | 0.879 | 0.990 | 0.990 | 0.907 | 0.990 |
| Ours P1, previous-window reference, 6 scales | 2/350 | 0.878 | 0.878–0.878 | – | 0.881 | 0.986 | 0.986 | 0.835 | 0.990 |
| Ours, mean of three training seeds (P9c prior), best inference | 2/350 | 0.867 | 0.867–0.867 | – | 0.862 | 0.988 | 0.988 | 0.877 | 0.994 |
| Ours P9c, 16 prefix references by minimum (random fallback: 25th percentile), both poolings | 2/350 | 0.866 | 0.866–0.866 | – | 0.862 | 0.988 | 0.988 | 0.887 | 0.997 |
| Ours, mean of three P9c seeds and the P12a model, best inference | 2/350 | 0.866 | 0.866–0.866 | – | 0.860 | 0.988 | 0.988 | 0.882 | 0.993 |
| Ours P9c, 16 prefix references by minimum (random fallback: mean), both poolings | 2/350 | 0.864 | 0.864–0.864 | – | 0.860 | 0.988 | 0.988 | 0.894 | 0.997 |
| Ours P9c, 16 prefix references by minimum (random fallback: minimum), both poolings | 2/350 | 0.855 | 0.855–0.855 | – | 0.850 | 0.986 | 0.986 | 0.856 | 0.993 |
| Ours P1, 1 random reference, 6 scales | 2/350 | 0.853 | 0.853–0.853 | – | 0.849 | 0.978 | 0.977 | 0.872 | 0.981 |
| Ours P6a, label margins always, 4 random references, 6 scales | 2/350 | 0.845 | 0.845–0.845 | – | 0.838 | 0.988 | 0.988 | 0.917 | 0.977 |
| Ours P9c, extremum-preserving pooling, 4 random references, 6 scales | 2/350 | 0.840 | 0.840–0.840 | – | 0.834 | 0.984 | 0.983 | 0.850 | 0.998 |
| Ours P14a, margins 1-32 and frequent outliers, 4 random references, 6 scales | 2/350 | 0.839 | 0.839–0.839 | – | 0.835 | 0.987 | 0.987 | 0.870 | 0.973 |
| Ours P7a, training seed 1, 4 random references, 6 scales | 2/350 | 0.839 | 0.839–0.839 | – | 0.839 | 0.987 | 0.987 | 0.880 | 0.985 |
| Ours P14c, P14a prior with the 14M model, 4 random references, 6 scales | 2/350 | 0.831 | 0.831–0.831 | – | 0.826 | 0.983 | 0.983 | 0.866 | 0.994 |
| Ours P9c, mean and extremum-preserving pooling, 4 random references, 6 scales | 2/350 | 0.825 | 0.825–0.825 | – | 0.817 | 0.985 | 0.984 | 0.863 | 0.996 |
| Ours P7a, label margins always and up to 128, 4 random references, 6 scales | 2/350 | 0.825 | 0.825–0.825 | – | 0.826 | 0.982 | 0.982 | 0.849 | 0.977 |
| Ours P9c seed 1, prefix references by minimum, fallback 25th percentile, both poolings | 2/350 | 0.825 | 0.825–0.825 | – | 0.822 | 0.984 | 0.984 | 0.850 | 0.975 |
| Ours P8b, P7a prior, 60-minute training, 4 random references, 6 scales | 2/350 | 0.825 | 0.825–0.825 | – | 0.818 | 0.984 | 0.984 | 0.864 | 0.991 |
| Ours P9c, 25th percentile over 16 references, mean and extremum pooling, 6 scales | 2/350 | 0.824 | 0.824–0.824 | – | 0.818 | 0.985 | 0.985 | 0.865 | 0.988 |
| Ours P2, previous-window reference, 6 scales | 2/350 | 0.824 | 0.824–0.824 | – | 0.824 | 0.974 | 0.974 | 0.801 | 0.999 |
| Ours P9c seed 2, 10th percentile over 16 references, mean and extremum pooling, 6 scales | 2/350 | 0.823 | 0.823–0.823 | – | 0.816 | 0.983 | 0.983 | 0.849 | 0.986 |
| Ours P12a (with intermittent activity), prefix references by minimum, fallback 25th percentile, both poolings | 2/350 | 0.822 | 0.822–0.822 | – | 0.815 | 0.987 | 0.987 | 0.896 | 0.999 |
| Ours P6c, training seed 1, 4 random references, 6 scales | 2/350 | 0.813 | 0.813–0.813 | – | 0.807 | 0.985 | 0.985 | 0.874 | 0.979 |
| Ours P6c, label margins always and up to 32, 4 random references, 6 scales | 2/350 | 0.812 | 0.812–0.812 | – | 0.800 | 0.982 | 0.982 | 0.830 | 0.962 |
| Ours P3a, 3 context windows, 6 scales | 2/350 | 0.809 | 0.809–0.809 | – | 0.797 | 0.973 | 0.973 | 0.834 | 0.981 |
| Ours P9c seed 2, 16 references by minimum, mean and extremum pooling, 6 scales | 2/350 | 0.803 | 0.803–0.803 | – | 0.796 | 0.978 | 0.977 | 0.815 | 0.989 |
| Ours P9c, 10th percentile over 16 references, mean and extremum pooling, 6 scales | 2/350 | 0.800 | 0.800–0.800 | – | 0.790 | 0.982 | 0.982 | 0.857 | 0.985 |
| Ours P9c, training seed 2, 16 random references, 6 scales | 2/350 | 0.796 | 0.796–0.796 | – | 0.789 | 0.981 | 0.981 | 0.842 | 0.995 |
| Ours P9c, P7a prior and frequent outliers, 4 random references, 6 scales | 2/350 | 0.795 | 0.795–0.795 | – | 0.793 | 0.981 | 0.981 | 0.843 | 0.997 |
| Ours P5b, persistent changes, 4 random references, 6 scales | 2/350 | 0.795 | 0.795–0.795 | – | 0.773 | 0.967 | 0.966 | 0.800 | 0.964 |
| Ours P9c, training seed 2, 4 random references, 6 scales | 2/350 | 0.794 | 0.794–0.794 | – | 0.790 | 0.979 | 0.979 | 0.825 | 0.997 |
| Ours P9c, 16 random references, 6 scales | 2/350 | 0.785 | 0.785–0.785 | – | 0.778 | 0.983 | 0.983 | 0.878 | 0.989 |
| Ours P9c, 16 references by minimum, mean and extremum pooling, 6 scales | 2/350 | 0.770 | 0.770–0.770 | – | 0.760 | 0.970 | 0.969 | 0.790 | 0.973 |
| Ours P12b, candidate prior, three reference windows read jointly, 4 random draws, 6 scales | 2/350 | 0.770 | 0.770–0.770 | – | 0.744 | 0.980 | 0.980 | 0.858 | 0.957 |
| Ours P14b, margins 1-128 and outliers in 30% of series, 4 random references, 6 scales | 2/350 | 0.761 | 0.761–0.761 | – | 0.761 | 0.975 | 0.975 | 0.803 | 0.975 |
| Ours P7b, label margins always, 4 to 64, 4 random references, 6 scales | 2/350 | 0.760 | 0.760–0.760 | – | 0.752 | 0.974 | 0.975 | 0.794 | 0.943 |
| Ours P10b, P7a prior, 14M-parameter model, learning rate 3e-4, 4 random references, 6 scales | 2/350 | 0.746 | 0.746–0.746 | – | 0.742 | 0.974 | 0.974 | 0.803 | 0.963 |
| Ours P9c seed 1, 10th percentile over 16 references, mean and extremum pooling, 6 scales | 2/350 | 0.744 | 0.744–0.744 | – | 0.721 | 0.969 | 0.969 | 0.763 | 0.957 |
| Ours P9c, 16 random references combined by minimum, 6 scales | 2/350 | 0.742 | 0.742–0.742 | – | 0.731 | 0.972 | 0.971 | 0.813 | 0.963 |
| Ours P9a, P7a prior and piecewise-constant levels, 4 random references, 6 scales | 2/350 | 0.737 | 0.737–0.737 | – | 0.718 | 0.975 | 0.975 | 0.820 | 0.951 |
| Ours P1, no reference, 6 scales | 2/350 | 0.735 | 0.735–0.735 | – | 0.726 | 0.974 | 0.973 | 0.801 | 0.983 |
| Ours P5c, label margins and persistent changes, 4 random references, 6 scales | 2/350 | 0.733 | 0.733–0.733 | – | 0.727 | 0.946 | 0.947 | 0.752 | 0.943 |
| Ours, mean of four models, frozen inference + prefix calibration + RMS over channels | 350/350 | 0.718 | 0.688–0.750 | 9.90 | 0.696 | 0.955 | 0.950 | 0.717 | 0.854 |
| Ours, single model (seed 2), frozen inference + prefix calibration + RMS over channels | 350/350 | 0.712 | 0.681–0.745 | 10.63 | 0.685 | 0.953 | 0.947 | 0.709 | 0.854 |
| Ours P9c seed 1, 16 references by minimum, mean and extremum pooling, 6 scales | 2/350 | 0.709 | 0.709–0.709 | – | 0.680 | 0.959 | 0.959 | 0.748 | 0.939 |
| Ablation of the frozen single model: prior with label margins, without frequent outliers | 350/350 | 0.707 | 0.676–0.739 | 12.05 | 0.669 | 0.938 | 0.929 | 0.692 | 0.793 |
| Ablation of the frozen single model: mean of three models (seeds 0, 1, 2) | 350/350 | 0.705 | 0.675–0.739 | 10.10 | 0.682 | 0.953 | 0.948 | 0.706 | 0.848 |
| Ablation of the frozen single model: mean of two models (seeds 0, 1) | 350/350 | 0.699 | 0.669–0.733 | 11.16 | 0.676 | 0.952 | 0.947 | 0.699 | 0.845 |
| Ours, single model (seed 1), frozen inference + prefix calibration + RMS over channels | 350/350 | 0.696 | 0.665–0.730 | 12.43 | 0.673 | 0.950 | 0.944 | 0.698 | 0.843 |
| Ours, single model (seed 0), frozen inference + prefix calibration + RMS over channels | 350/350 | 0.694 | 0.662–0.728 | 11.46 | 0.669 | 0.951 | 0.946 | 0.694 | 0.844 |
| Ablation of the frozen single model: two-valued channels scored | 350/350 | 0.694 | 0.662–0.728 | 11.46 | 0.669 | 0.951 | 0.946 | 0.694 | 0.844 |
| Ablation of the frozen single model: references combined by mean instead of minimum | 350/350 | 0.691 | 0.660–0.725 | 12.23 | 0.668 | 0.952 | 0.946 | 0.692 | 0.843 |
| Ablation of the frozen single model: 4 prefix references | 350/350 | 0.691 | 0.660–0.724 | 12.49 | 0.668 | 0.949 | 0.943 | 0.692 | 0.846 |
| Ablation of the frozen single model: 1 prefix reference | 350/350 | 0.691 | 0.658–0.725 | 12.61 | 0.665 | 0.949 | 0.943 | 0.687 | 0.832 |
| Ours, single model (seed 0), frozen inference | 350/350 | 0.691 | 0.659–0.724 | 11.59 | 0.666 | 0.951 | 0.945 | 0.691 | 0.845 |
| Ours, single model (intermittent-activity prior), frozen inference + prefix calibration + RMS over channels | 350/350 | 0.690 | 0.658–0.722 | 12.77 | 0.661 | 0.943 | 0.936 | 0.693 | 0.813 |
| Ours P4, real corpus only, 4 random references, 6 scales | 2/350 | 0.689 | 0.689–0.689 | – | 0.666 | 0.890 | 0.890 | 0.754 | 0.955 |
| Ours P9c, training seed 1, 16 random references, 6 scales | 2/350 | 0.687 | 0.687–0.687 | – | 0.677 | 0.968 | 0.968 | 0.763 | 0.962 |
| Ours P11a, P7a prior and fast intermittent activity, 4 random references, 6 scales | 2/350 | 0.687 | 0.687–0.687 | – | 0.668 | 0.969 | 0.969 | 0.777 | 0.948 |
| Ablation of the frozen single model: mean pooling only | 350/350 | 0.685 | 0.652–0.719 | 12.94 | 0.662 | 0.951 | 0.946 | 0.686 | 0.833 |
| Ablation of the frozen single model: prefix not trusted | 350/350 | 0.683 | 0.651–0.717 | 13.23 | 0.659 | 0.945 | 0.939 | 0.685 | 0.836 |
| Ablation of the frozen single model: 14M-parameter model on the mixture prior | 350/350 | 0.682 | 0.651–0.716 | 12.15 | 0.657 | 0.948 | 0.944 | 0.691 | 0.810 |
| Ablation of the frozen single model: no training prefix: 16 random windows of the series as references (25th percentile), no calibration | 350/350 | 0.674 | 0.642–0.708 | 13.64 | 0.653 | 0.944 | 0.938 | 0.681 | 0.839 |
| Ours P9c, training seed 1, 4 random references, 6 scales | 2/350 | 0.674 | 0.674–0.674 | – | 0.665 | 0.963 | 0.963 | 0.760 | 0.962 |
| The same ablation retrained on the current generator with the step budget of the frozen model (64,000 steps) | 350/350 | 0.664 | 0.632–0.698 | 13.57 | 0.646 | 0.932 | 0.916 | 0.670 | 0.842 |
| Ablation of the frozen single model: resolutions 1 to 8 | 350/350 | 0.659 | 0.626–0.693 | 13.59 | 0.636 | 0.941 | 0.935 | 0.668 | 0.845 |
| Ablation of the frozen single model: base prior (no label margins, no frequent outliers) | 350/350 | 0.649 | 0.617–0.683 | 14.95 | 0.627 | 0.926 | 0.909 | 0.655 | 0.836 |
| Ours P3b, no reference, wider prior, 6 scales | 2/350 | 0.648 | 0.648–0.648 | – | 0.634 | 0.951 | 0.950 | 0.708 | 0.959 |
| Ours P12a, candidate prior (margins, outliers, fast intermittent activity), one reference window, 4 random draws, 6 scales | 2/350 | 0.626 | 0.626–0.626 | – | 0.617 | 0.961 | 0.961 | 0.782 | 0.965 |
| Ours P4, half real corpus, 4 random references, 6 scales | 2/350 | 0.580 | 0.580–0.580 | – | 0.555 | 0.856 | 0.856 | 0.689 | 0.953 |
| Ablation of the frozen single model: native resolution only | 350/350 | 0.495 | 0.460–0.533 | 18.85 | 0.483 | 0.828 | 0.819 | 0.532 | 0.813 |
| Time-RCD (zero-shot) | 350/350 | 0.491 | 0.455–0.527 | 18.74 | 0.472 | 0.879 | 0.853 | 0.528 | 0.752 |
| Sub-PCA | 350/350 | 0.417 | 0.378–0.458 | 20.39 | 0.377 | 0.759 | 0.714 | 0.417 | 0.572 |
| TSPulse (zero-shot) | 350/350 | 0.411 | 0.377–0.449 | 21.28 | 0.324 | 0.786 | 0.742 | 0.390 | 0.621 |
| POLY | 350/350 | 0.387 | 0.355–0.423 | 21.27 | 0.313 | 0.758 | 0.727 | 0.373 | 0.548 |
| KShapeAD | 339/350 | 0.381 | 0.342–0.420 | 20.60 | 0.343 | 0.738 | 0.718 | 0.385 | 0.601 |
| Moving variance (96) | 350/350 | 0.380 | 0.346–0.418 | 22.16 | 0.316 | 0.745 | 0.685 | 0.376 | 0.580 |
| Ours P9b, P7a prior and intermittent activity, 4 random references, 6 scales | 2/350 | 0.357 | 0.357–0.357 | – | 0.349 | 0.849 | 0.848 | 0.503 | 0.882 |
| Ours P1, prefix reference, 1 scale | 2/350 | 0.350 | 0.350–0.350 | – | 0.349 | 0.840 | 0.839 | 0.443 | 0.985 |
| SR | 350/350 | 0.286 | 0.255–0.320 | 23.63 | 0.279 | 0.769 | 0.703 | 0.333 | 0.872 |
| Squared difference | 350/350 | 0.251 | 0.222–0.283 | 25.03 | 0.227 | 0.699 | 0.626 | 0.292 | 0.803 |
| Ours P2, no reference, 6 scales | 2/350 | 0.195 | 0.195–0.195 | – | 0.182 | 0.579 | 0.596 | 0.358 | 0.770 |
| Ours P1, previous-window reference, 1 scale | 2/350 | 0.187 | 0.187–0.187 | – | 0.185 | 0.612 | 0.610 | 0.258 | 0.976 |
| Ours P1, no reference, 1 scale | 2/350 | 0.177 | 0.177–0.177 | – | 0.176 | 0.685 | 0.684 | 0.328 | 0.932 |
| Random score | 350/350 | 0.088 | 0.074–0.104 | 28.11 | 0.045 | 0.623 | 0.495 | 0.085 | 0.565 |

## Reproduction check against TSB-AD's published per-series VUS-PR

| Detector | n | Ours | Published | Mean abs diff | Max abs diff | Pearson r |
|---|---|---|---|---|---|---|
| Syntropic (prefix statistics + Time-RCD) | 2 | 0.998 | 0.998 | 0.000 | 0.000 | – |
| Time-RCD (zero-shot) | 350 | 0.491 | 0.522 | 0.090 | 0.891 | 0.900 |
| Sub-PCA | 350 | 0.417 | 0.423 | 0.015 | 0.545 | 0.985 |
| TSPulse (zero-shot) | 350 | 0.411 | 0.480 | 0.073 | 0.997 | 0.847 |
| POLY | 350 | 0.387 | 0.390 | 0.018 | 0.850 | 0.969 |
| KShapeAD | 339 | 0.381 | 0.395 | 0.063 | 0.999 | 0.893 |
| SR | 350 | 0.286 | 0.324 | 0.074 | 0.789 | 0.893 |

## Cost (detector run only, this machine)

| Detector | Total s | Mean s per series | Points per s | Peak GPU MB | Parallel workers |
|---|---|---|---|---|---|
| Syntropic (prefix statistics + Time-RCD) | 2.9 | 1.45 | 29728 | 575 | [1] |
| Ours P10a, P7a prior, 14M-parameter model, learning rate 1e-3 (did not train), 4 random references, 6 scales | 0.2 | 0.11 | 406405 | 378 | [1] |
| Ours P2, prefix reference, 6 scales | 0.0 | 0.02 | 2694077 | 167 | [1] |
| Ours P4, synthetic only, 4 random references, 6 scales | 0.1 | 0.06 | 754477 | 169 | [1] |
| Ours P1, prefix reference, 6 scales | 0.0 | 0.02 | 2685503 | 167 | [1] |
| Ours, mean of four models, frozen inference | 11.4 | 5.71 | 7538 | 202 | [1] |
| Ours, single model (seed 0), frozen inference with nearest prefix windows as references | 0.8 | 0.40 | 108611 | 171 | [1] |
| Ours P14c (14M), prefix references by minimum, fallback 25th percentile, both poolings | 1.3 | 0.66 | 65647 | 380 | [1] |
| Ours P5a, label margins, 4 random references, 6 scales | 0.4 | 0.19 | 227110 | 169 | [1] |
| Ours P3b, 3 context windows, wider prior, 6 scales | 0.1 | 0.04 | 1098791 | 311 | [1] |
| Ours P9c seed 2, prefix references by minimum, fallback 25th percentile, both poolings | 0.8 | 0.40 | 106906 | 171 | [1] |
| Ours P1, 4 random references, 6 scales | 0.1 | 0.06 | 712104 | 169 | [1] |
| Ours, one 14M model on the mixture prior, frozen inference | 1.8 | 0.89 | 48352 | 380 | [1] |
| Ours P7c, label margins always and up to 32, frequent outliers, 4 random references, 6 scales | 0.1 | 0.06 | 713001 | 169 | [1] |
| Ours P6b, label margins up to 32, 4 random references, 6 scales | 0.4 | 0.20 | 215848 | 169 | [1] |
| Ours P1, previous-window reference, 6 scales | 0.0 | 0.02 | 2696197 | 167 | [1] |
| Ours, mean of three training seeds (P9c prior), best inference | 2.3 | 1.17 | 36889 | 191 | [1] |
| Ours P9c, 16 prefix references by minimum (random fallback: 25th percentile), both poolings | 1.1 | 0.55 | 77931 | 171 | [1] |
| Ours, mean of three P9c seeds and the P12a model, best inference | 3.1 | 1.56 | 27567 | 202 | [1] |
| Ours P9c, 16 prefix references by minimum (random fallback: mean), both poolings | 0.8 | 0.39 | 111332 | 171 | [1] |
| Ours P9c, 16 prefix references by minimum (random fallback: minimum), both poolings | 0.8 | 0.40 | 108452 | 171 | [1] |
| Ours P1, 1 random reference, 6 scales | 0.0 | 0.02 | 2652798 | 167 | [1] |
| Ours P6a, label margins always, 4 random references, 6 scales | 0.2 | 0.10 | 430184 | 169 | [1] |
| Ours P9c, extremum-preserving pooling, 4 random references, 6 scales | 0.4 | 0.19 | 231045 | 169 | [1] |
| Ours P14a, margins 1-32 and frequent outliers, 4 random references, 6 scales | 0.1 | 0.07 | 641210 | 169 | [1] |
| Ours P7a, training seed 1, 4 random references, 6 scales | 0.1 | 0.06 | 748448 | 169 | [1] |
| Ours P14c, P14a prior with the 14M model, 4 random references, 6 scales | 0.3 | 0.14 | 305083 | 378 | [1] |
| Ours P9c, mean and extremum-preserving pooling, 4 random references, 6 scales | 0.7 | 0.36 | 118236 | 169 | [1] |
| Ours P7a, label margins always and up to 128, 4 random references, 6 scales | 0.4 | 0.19 | 225506 | 169 | [1] |
| Ours P9c seed 1, prefix references by minimum, fallback 25th percentile, both poolings | 0.8 | 0.39 | 111486 | 171 | [1] |
| Ours P8b, P7a prior, 60-minute training, 4 random references, 6 scales | 0.1 | 0.06 | 747243 | 169 | [1] |
| Ours P9c, 25th percentile over 16 references, mean and extremum pooling, 6 scales | 2.3 | 1.13 | 38141 | 171 | [1] |
| Ours P2, previous-window reference, 6 scales | 0.0 | 0.02 | 2738350 | 167 | [1] |
| Ours P9c seed 2, 10th percentile over 16 references, mean and extremum pooling, 6 scales | 0.8 | 0.42 | 103172 | 171 | [1] |
| Ours P12a (with intermittent activity), prefix references by minimum, fallback 25th percentile, both poolings | 0.8 | 0.40 | 108143 | 171 | [1] |
| Ours P6c, training seed 1, 4 random references, 6 scales | 0.1 | 0.06 | 749537 | 169 | [1] |
| Ours P6c, label margins always and up to 32, 4 random references, 6 scales | 0.1 | 0.06 | 756627 | 169 | [1] |
| Ours P3a, 3 context windows, 6 scales | 0.1 | 0.04 | 1088059 | 311 | [1] |
| Ours P9c seed 2, 16 references by minimum, mean and extremum pooling, 6 scales | 0.8 | 0.39 | 109803 | 171 | [1] |
| Ours P9c, 10th percentile over 16 references, mean and extremum pooling, 6 scales | 2.9 | 1.44 | 29997 | 171 | [1] |
| Ours P9c, training seed 2, 16 random references, 6 scales | 0.5 | 0.24 | 182862 | 171 | [1] |
| Ours P9c, P7a prior and frequent outliers, 4 random references, 6 scales | 0.1 | 0.06 | 721487 | 169 | [1] |
| Ours P5b, persistent changes, 4 random references, 6 scales | 0.4 | 0.20 | 217468 | 169 | [1] |
| Ours P9c, training seed 2, 4 random references, 6 scales | 0.1 | 0.06 | 734925 | 169 | [1] |
| Ours P9c, 16 random references, 6 scales | 0.4 | 0.22 | 195420 | 171 | [1] |
| Ours P9c, 16 references by minimum, mean and extremum pooling, 6 scales | 2.7 | 1.33 | 32406 | 171 | [1] |
| Ours P12b, candidate prior, three reference windows read jointly, 4 random draws, 6 scales | 0.2 | 0.08 | 563964 | 311 | [1] |
| Ours P14b, margins 1-128 and outliers in 30% of series, 4 random references, 6 scales | 0.1 | 0.06 | 711154 | 169 | [1] |
| Ours P7b, label margins always, 4 to 64, 4 random references, 6 scales | 0.4 | 0.20 | 220238 | 169 | [1] |
| Ours P10b, P7a prior, 14M-parameter model, learning rate 3e-4, 4 random references, 6 scales | 0.2 | 0.10 | 414040 | 378 | [1] |
| Ours P9c seed 1, 10th percentile over 16 references, mean and extremum pooling, 6 scales | 0.8 | 0.39 | 109839 | 171 | [1] |
| Ours P9c, 16 random references combined by minimum, 6 scales | 0.5 | 0.27 | 157668 | 171 | [1] |
| Ours P9a, P7a prior and piecewise-constant levels, 4 random references, 6 scales | 0.8 | 0.38 | 113234 | 169 | [1] |
| Ours P1, no reference, 6 scales | 0.0 | 0.01 | 3085266 | 89 | [1] |
| Ours P5c, label margins and persistent changes, 4 random references, 6 scales | 0.1 | 0.06 | 741887 | 169 | [1] |
| Ours, mean of four models, frozen inference + prefix calibration + RMS over channels | 578.8 | 1.65 | 31376 | 554 | [1] |
| Ours, single model (seed 2), frozen inference + prefix calibration + RMS over channels | 137.4 | 0.39 | 132210 | 524 | [1] |
| Ours P9c seed 1, 16 references by minimum, mean and extremum pooling, 6 scales | 2.8 | 1.41 | 30479 | 171 | [1] |
| Ablation of the frozen single model: prior with label margins, without frequent outliers | 137.9 | 0.39 | 131667 | 524 | [1] |
| Ablation of the frozen single model: mean of three models (seeds 0, 1, 2) | 415.9 | 1.19 | 43668 | 544 | [1] |
| Ablation of the frozen single model: mean of two models (seeds 0, 1) | 273.5 | 0.78 | 66394 | 534 | [1] |
| Ours, single model (seed 1), frozen inference + prefix calibration + RMS over channels | 140.6 | 0.40 | 129151 | 524 | [1] |
| Ours, single model (seed 0), frozen inference + prefix calibration + RMS over channels | 138.5 | 0.40 | 131121 | 524 | [1] |
| Ablation of the frozen single model: two-valued channels scored | 137.6 | 0.39 | 131983 | 524 | [1] |
| Ablation of the frozen single model: references combined by mean instead of minimum | 137.8 | 0.39 | 131801 | 524 | [1] |
| Ablation of the frozen single model: 4 prefix references | 39.1 | 0.11 | 464899 | 482 | [1] |
| Ablation of the frozen single model: 1 prefix reference | 12.6 | 0.04 | 1442689 | 472 | [1] |
| Ours, single model (seed 0), frozen inference | 148.6 | 0.42 | 122246 | 524 | [1] |
| Ours, single model (intermittent-activity prior), frozen inference + prefix calibration + RMS over channels | 143.3 | 0.41 | 126760 | 524 | [1] |
| Ours P4, real corpus only, 4 random references, 6 scales | 0.1 | 0.06 | 749331 | 169 | [1] |
| Ours P9c, training seed 1, 16 random references, 6 scales | 0.4 | 0.22 | 193581 | 171 | [1] |
| Ours P11a, P7a prior and fast intermittent activity, 4 random references, 6 scales | 0.1 | 0.06 | 749218 | 169 | [1] |
| Ablation of the frozen single model: mean pooling only | 84.9 | 0.24 | 213936 | 524 | [1] |
| Ablation of the frozen single model: prefix not trusted | 137.1 | 0.39 | 132444 | 524 | [1] |
| Ablation of the frozen single model: 14M-parameter model on the mixture prior | 280.1 | 0.80 | 64830 | 1025 | [1] |
| Ablation of the frozen single model: no training prefix: 16 random windows of the series as references (25th percentile), no calibration | 137.8 | 0.39 | 131780 | 524 | [1] |
| Ours P9c, training seed 1, 4 random references, 6 scales | 0.1 | 0.06 | 752848 | 169 | [1] |
| The same ablation retrained on the current generator with the step budget of the frozen model (64,000 steps) | 137.0 | 0.39 | 132520 | 524 | [1] |
| Ablation of the frozen single model: resolutions 1 to 8 | 109.5 | 0.31 | 165858 | 524 | [1] |
| Ablation of the frozen single model: base prior (no label margins, no frequent outliers) | 137.0 | 0.39 | 132567 | 524 | [1] |
| Ours P3b, no reference, wider prior, 6 scales | 0.0 | 0.01 | 3077209 | 89 | [1] |
| Ours P12a, candidate prior (margins, outliers, fast intermittent activity), one reference window, 4 random draws, 6 scales | 0.1 | 0.06 | 753081 | 169 | [1] |
| Ours P4, half real corpus, 4 random references, 6 scales | 0.1 | 0.06 | 756635 | 169 | [1] |
| Ablation of the frozen single model: native resolution only | 29.6 | 0.08 | 614223 | 524 | [1] |
| Time-RCD (zero-shot) | 326.3 | 0.93 | 55647 | 4264 | [1] |
| Sub-PCA | 600.0 | 1.71 | 30269 | – | [2, 8] |
| TSPulse (zero-shot) | 8104.7 | 23.16 | 2241 | 204 | [1] |
| POLY | 49.2 | 0.14 | 369288 | – | [8] |
| KShapeAD | 28508.5 | 84.10 | 636 | – | [8] |
| Moving variance (96) | 0.5 | 0.00 | 35693620 | – | [8] |
| Ours P9b, P7a prior and intermittent activity, 4 random references, 6 scales | 0.4 | 0.21 | 208802 | 169 | [1] |
| Ours P1, prefix reference, 1 scale | 0.0 | 0.00 | 10491228 | 167 | [1] |
| SR | 8.7 | 0.02 | 2076241 | – | [8] |
| Squared difference | 0.2 | 0.00 | 99893658 | – | [8] |
| Ours P2, no reference, 6 scales | 0.0 | 0.01 | 3168702 | 89 | [1] |
| Ours P1, previous-window reference, 1 scale | 0.0 | 0.00 | 10559893 | 167 | [1] |
| Ours P1, no reference, 1 scale | 0.0 | 0.00 | 17062545 | 89 | [1] |
| Random score | 0.1 | 0.00 | 240368151 | – | [8] |
