<!-- Rendered from leaderboard_U_tuning.json; regenerate, do not edit. -->

# TSB-AD-U tuning split (48 series, region: full)

Mean VUS-PR with 95% bootstrap interval over series; average rank over the 47 series shared by the detectors that cover the split. F1-family columns are oracle maxima over thresholds.

| Detector | n | VUS-PR | 95% CI | Avg rank | AUC-PR | VUS-ROC | AUC-ROC | Standard-F1 | PA-F1 |
|---|---|---|---|---|---|---|---|---|---|
| Ours, mean of four models, frozen inference | 48/48 | 0.685 | 0.598–0.773 | 28.98 | 0.697 | 0.972 | 0.962 | 0.713 | 0.857 |
| Ours, mean of four models, frozen inference + prefix calibration + RMS over channels | 48/48 | 0.685 | 0.598–0.773 | 29.52 | 0.697 | 0.970 | 0.959 | 0.712 | 0.856 |
| Ablation of the frozen single model: prior with label margins, without frequent outliers | 48/48 | 0.684 | 0.595–0.764 | 35.94 | 0.661 | 0.952 | 0.933 | 0.679 | 0.781 |
| Ours, mean of three P9c seeds and the P12a model, best inference | 48/48 | 0.683 | 0.597–0.771 | 30.03 | 0.695 | 0.971 | 0.961 | 0.712 | 0.856 |
| Ours, single model (seed 2), frozen inference + prefix calibration + RMS over channels | 48/48 | 0.674 | 0.582–0.768 | 36.71 | 0.680 | 0.968 | 0.956 | 0.690 | 0.834 |
| Ours P9c seed 2, prefix references by minimum, fallback 25th percentile, both poolings | 48/48 | 0.669 | 0.576–0.762 | 39.32 | 0.676 | 0.967 | 0.957 | 0.688 | 0.834 |
| Ours P9c seed 2, 10th percentile over 16 references, mean and extremum pooling, 6 scales | 48/48 | 0.664 | 0.571–0.755 | 40.85 | 0.675 | 0.969 | 0.959 | 0.691 | 0.840 |
| Ablation of the frozen single model: mean of three models (seeds 0, 1, 2) | 48/48 | 0.663 | 0.570–0.755 | 35.09 | 0.670 | 0.969 | 0.959 | 0.691 | 0.833 |
| Ours P9c seed 2, 16 references by minimum, mean and extremum pooling, 6 scales | 48/48 | 0.662 | 0.572–0.752 | 39.43 | 0.675 | 0.970 | 0.959 | 0.688 | 0.846 |
| Ours, mean of three training seeds (P9c prior), best inference | 48/48 | 0.659 | 0.567–0.751 | 36.65 | 0.665 | 0.969 | 0.959 | 0.688 | 0.833 |
| Ours P9c, 10th percentile over 16 references, mean and extremum pooling, 6 scales | 48/48 | 0.658 | 0.570–0.744 | 33.96 | 0.670 | 0.967 | 0.957 | 0.691 | 0.841 |
| Ours, single model (seed 0), frozen inference + prefix calibration + RMS over channels | 48/48 | 0.657 | 0.566–0.749 | 32.77 | 0.665 | 0.966 | 0.956 | 0.681 | 0.828 |
| Ablation of the frozen single model: two-valued channels scored | 48/48 | 0.657 | 0.566–0.749 | 32.77 | 0.665 | 0.966 | 0.956 | 0.681 | 0.828 |
| Ours, single model (seed 0), frozen inference | 48/48 | 0.657 | 0.566–0.749 | 32.01 | 0.666 | 0.967 | 0.958 | 0.682 | 0.833 |
| Ours P9c, 16 references by minimum, mean and extremum pooling, 6 scales | 48/48 | 0.657 | 0.569–0.743 | 33.71 | 0.655 | 0.965 | 0.954 | 0.681 | 0.835 |
| Ablation of the frozen single model: mean of two models (seeds 0, 1) | 48/48 | 0.656 | 0.564–0.749 | 34.03 | 0.659 | 0.971 | 0.960 | 0.683 | 0.824 |
| Ours, single model (seed 0), frozen inference with nearest prefix windows as references | 48/48 | 0.656 | 0.565–0.749 | 32.43 | 0.667 | 0.967 | 0.958 | 0.684 | 0.833 |
| Ours P9c, 16 prefix references by minimum (random fallback: minimum), both poolings | 48/48 | 0.656 | 0.565–0.744 | 35.05 | 0.656 | 0.964 | 0.954 | 0.679 | 0.834 |
| Ours P9c, 16 prefix references by minimum (random fallback: 25th percentile), both poolings | 48/48 | 0.655 | 0.564–0.747 | 33.62 | 0.664 | 0.966 | 0.957 | 0.681 | 0.833 |
| Ablation of the frozen single model: prefix not trusted | 48/48 | 0.655 | 0.563–0.746 | 34.68 | 0.663 | 0.964 | 0.955 | 0.680 | 0.827 |
| Ablation of the frozen single model: references combined by mean instead of minimum | 48/48 | 0.654 | 0.560–0.746 | 34.80 | 0.660 | 0.966 | 0.957 | 0.676 | 0.825 |
| Ours P9c, 25th percentile over 16 references, mean and extremum pooling, 6 scales | 48/48 | 0.653 | 0.561–0.743 | 34.85 | 0.659 | 0.966 | 0.957 | 0.680 | 0.831 |
| Ablation of the frozen single model: no training prefix: 16 random windows of the series as references (25th percentile), no calibration | 48/48 | 0.653 | 0.561–0.743 | 34.90 | 0.659 | 0.966 | 0.957 | 0.680 | 0.831 |
| Syntropic (prefix statistics + Time-RCD) | 48/48 | 0.653 | 0.559–0.741 | 38.73 | 0.648 | 0.963 | 0.939 | 0.680 | 0.782 |
| Ours P12a (with intermittent activity), prefix references by minimum, fallback 25th percentile, both poolings | 48/48 | 0.652 | 0.562–0.740 | 38.87 | 0.659 | 0.957 | 0.941 | 0.685 | 0.827 |
| Ours, single model (intermittent-activity prior), frozen inference + prefix calibration + RMS over channels | 48/48 | 0.651 | 0.561–0.740 | 37.87 | 0.661 | 0.953 | 0.938 | 0.681 | 0.822 |
| Ablation of the frozen single model: mean pooling only | 48/48 | 0.650 | 0.555–0.743 | 36.78 | 0.644 | 0.967 | 0.957 | 0.674 | 0.806 |
| Ablation of the frozen single model: 4 prefix references | 48/48 | 0.648 | 0.557–0.737 | 36.41 | 0.655 | 0.966 | 0.957 | 0.672 | 0.828 |
| Ours P9c, 16 prefix references by minimum (random fallback: mean), both poolings | 48/48 | 0.647 | 0.555–0.737 | 35.60 | 0.655 | 0.965 | 0.956 | 0.675 | 0.829 |
| Ours P7a, label margins always and up to 128, 4 random references, 6 scales | 48/48 | 0.646 | 0.550–0.733 | 44.00 | 0.620 | 0.944 | 0.925 | 0.650 | 0.742 |
| Ours P9c, training seed 2, 16 random references, 6 scales | 48/48 | 0.643 | 0.549–0.738 | 43.10 | 0.640 | 0.963 | 0.952 | 0.666 | 0.813 |
| Ablation of the frozen single model: 14M-parameter model on the mixture prior | 48/48 | 0.643 | 0.545–0.733 | 38.20 | 0.653 | 0.953 | 0.943 | 0.682 | 0.820 |
| Ablation of the frozen single model: resolutions 1 to 8 | 48/48 | 0.643 | 0.554–0.731 | 40.17 | 0.630 | 0.966 | 0.955 | 0.666 | 0.829 |
| Ours P9c, mean and extremum-preserving pooling, 4 random references, 6 scales | 48/48 | 0.642 | 0.549–0.733 | 39.21 | 0.644 | 0.962 | 0.952 | 0.669 | 0.829 |
| Ours P9c, 16 random references combined by minimum, 6 scales | 48/48 | 0.641 | 0.552–0.728 | 40.29 | 0.635 | 0.966 | 0.955 | 0.670 | 0.821 |
| Ours, single model (seed 1), frozen inference + prefix calibration + RMS over channels | 48/48 | 0.641 | 0.548–0.731 | 41.65 | 0.637 | 0.972 | 0.958 | 0.662 | 0.809 |
| Ours, one 14M model on the mixture prior, frozen inference | 48/48 | 0.641 | 0.542–0.731 | 37.84 | 0.653 | 0.954 | 0.944 | 0.680 | 0.819 |
| Ours P9c seed 1, 10th percentile over 16 references, mean and extremum pooling, 6 scales | 48/48 | 0.640 | 0.547–0.730 | 44.31 | 0.641 | 0.970 | 0.955 | 0.670 | 0.809 |
| Ours P9c seed 1, prefix references by minimum, fallback 25th percentile, both poolings | 48/48 | 0.639 | 0.547–0.729 | 42.56 | 0.632 | 0.971 | 0.958 | 0.661 | 0.809 |
| Ours P9c, 16 random references, 6 scales | 48/48 | 0.638 | 0.544–0.731 | 40.84 | 0.632 | 0.962 | 0.953 | 0.664 | 0.803 |
| Ablation of the frozen single model: 1 prefix reference | 48/48 | 0.637 | 0.542–0.730 | 39.20 | 0.635 | 0.956 | 0.947 | 0.661 | 0.822 |
| Ours P9c, training seed 2, 4 random references, 6 scales | 48/48 | 0.632 | 0.537–0.728 | 46.96 | 0.630 | 0.962 | 0.952 | 0.657 | 0.802 |
| Ours P9c, extremum-preserving pooling, 4 random references, 6 scales | 48/48 | 0.629 | 0.538–0.722 | 40.95 | 0.638 | 0.957 | 0.944 | 0.670 | 0.833 |
| Ours P14b, margins 1-128 and outliers in 30% of series, 4 random references, 6 scales | 48/48 | 0.626 | 0.528–0.720 | 46.10 | 0.614 | 0.960 | 0.948 | 0.641 | 0.790 |
| Ours P9c, P7a prior and frequent outliers, 4 random references, 6 scales | 48/48 | 0.626 | 0.530–0.720 | 43.14 | 0.617 | 0.962 | 0.953 | 0.654 | 0.793 |
| Ours P14c (14M), prefix references by minimum, fallback 25th percentile, both poolings | 48/48 | 0.624 | 0.533–0.717 | 39.21 | 0.644 | 0.961 | 0.951 | 0.670 | 0.840 |
| Ours P12a, candidate prior (margins, outliers, fast intermittent activity), one reference window, 4 random draws, 6 scales | 48/48 | 0.623 | 0.531–0.715 | 46.34 | 0.632 | 0.954 | 0.940 | 0.663 | 0.805 |
| Ours P9c seed 1, 16 references by minimum, mean and extremum pooling, 6 scales | 48/48 | 0.621 | 0.529–0.708 | 46.51 | 0.617 | 0.968 | 0.952 | 0.643 | 0.806 |
| Ours P7a, training seed 1, 4 random references, 6 scales | 48/48 | 0.620 | 0.524–0.712 | 45.34 | 0.600 | 0.948 | 0.928 | 0.627 | 0.729 |
| Ours P6c, label margins always and up to 32, 4 random references, 6 scales | 48/48 | 0.616 | 0.521–0.705 | 44.34 | 0.604 | 0.946 | 0.925 | 0.629 | 0.745 |
| Ours P9a, P7a prior and piecewise-constant levels, 4 random references, 6 scales | 48/48 | 0.615 | 0.523–0.703 | 47.41 | 0.602 | 0.944 | 0.924 | 0.630 | 0.758 |
| Ours P7b, label margins always, 4 to 64, 4 random references, 6 scales | 48/48 | 0.612 | 0.516–0.701 | 45.36 | 0.568 | 0.948 | 0.928 | 0.611 | 0.670 |
| Ours P14c, P14a prior with the 14M model, 4 random references, 6 scales | 48/48 | 0.612 | 0.522–0.703 | 46.85 | 0.611 | 0.946 | 0.935 | 0.648 | 0.799 |
| Ours P8b, P7a prior, 60-minute training, 4 random references, 6 scales | 48/48 | 0.611 | 0.517–0.702 | 44.09 | 0.604 | 0.947 | 0.928 | 0.627 | 0.729 |
| Ours P10b, P7a prior, 14M-parameter model, learning rate 3e-4, 4 random references, 6 scales | 48/48 | 0.608 | 0.513–0.697 | 45.18 | 0.591 | 0.946 | 0.929 | 0.627 | 0.735 |
| Ours P9c, training seed 1, 16 random references, 6 scales | 48/48 | 0.608 | 0.510–0.702 | 48.39 | 0.598 | 0.962 | 0.950 | 0.634 | 0.776 |
| Ours P14a, margins 1-32 and frequent outliers, 4 random references, 6 scales | 48/48 | 0.607 | 0.516–0.700 | 47.95 | 0.606 | 0.950 | 0.940 | 0.642 | 0.814 |
| Ours P6c, training seed 1, 4 random references, 6 scales | 48/48 | 0.606 | 0.514–0.695 | 47.63 | 0.589 | 0.944 | 0.922 | 0.613 | 0.733 |
| Ours P12b, candidate prior, three reference windows read jointly, 4 random draws, 6 scales | 48/48 | 0.605 | 0.510–0.700 | 44.45 | 0.614 | 0.952 | 0.937 | 0.643 | 0.799 |
| Ours P7c, label margins always and up to 32, frequent outliers, 4 random references, 6 scales | 48/48 | 0.605 | 0.509–0.702 | 43.54 | 0.613 | 0.947 | 0.937 | 0.648 | 0.813 |
| Ours P9c, training seed 1, 4 random references, 6 scales | 48/48 | 0.599 | 0.499–0.696 | 50.32 | 0.587 | 0.958 | 0.945 | 0.621 | 0.768 |
| The same ablation retrained on the current generator with the step budget of the frozen model (64,000 steps) | 48/48 | 0.599 | 0.505–0.689 | 49.48 | 0.596 | 0.924 | 0.898 | 0.614 | 0.802 |
| Ours P6a, label margins always, 4 random references, 6 scales | 48/48 | 0.595 | 0.496–0.688 | 48.45 | 0.591 | 0.919 | 0.898 | 0.622 | 0.754 |
| Ours P9b, P7a prior and intermittent activity, 4 random references, 6 scales | 48/48 | 0.590 | 0.498–0.681 | 51.16 | 0.555 | 0.938 | 0.920 | 0.591 | 0.724 |
| Ours P11a, P7a prior and fast intermittent activity, 4 random references, 6 scales | 48/48 | 0.588 | 0.494–0.680 | 50.96 | 0.567 | 0.946 | 0.930 | 0.600 | 0.703 |
| Ours P6b, label margins up to 32, 4 random references, 6 scales | 48/48 | 0.585 | 0.488–0.678 | 48.94 | 0.586 | 0.938 | 0.913 | 0.609 | 0.776 |
| Ablation of the frozen single model: base prior (no label margins, no frequent outliers) | 48/48 | 0.581 | 0.487–0.673 | 51.84 | 0.571 | 0.922 | 0.897 | 0.608 | 0.807 |
| Ours P5a, label margins, 4 random references, 6 scales | 48/48 | 0.578 | 0.482–0.670 | 50.23 | 0.583 | 0.922 | 0.899 | 0.607 | 0.773 |
| Ours P5c, label margins and persistent changes, 4 random references, 6 scales | 48/48 | 0.568 | 0.476–0.660 | 53.77 | 0.571 | 0.916 | 0.897 | 0.601 | 0.781 |
| Ours P1, 4 random references, 6 scales | 48/48 | 0.543 | 0.443–0.642 | 58.90 | 0.533 | 0.902 | 0.872 | 0.571 | 0.773 |
| Ours P4, synthetic only, 4 random references, 6 scales | 48/48 | 0.540 | 0.442–0.634 | 58.65 | 0.536 | 0.897 | 0.871 | 0.571 | 0.776 |
| Ours P4, half real corpus, 4 random references, 6 scales | 48/48 | 0.538 | 0.447–0.636 | 58.29 | 0.530 | 0.902 | 0.883 | 0.573 | 0.764 |
| Ours P5b, persistent changes, 4 random references, 6 scales | 48/48 | 0.534 | 0.440–0.627 | 59.36 | 0.538 | 0.902 | 0.879 | 0.581 | 0.780 |
| Ours P1, 1 random reference, 6 scales | 48/48 | 0.527 | 0.430–0.620 | 65.29 | 0.513 | 0.895 | 0.868 | 0.551 | 0.778 |
| Ablation of the frozen single model: native resolution only | 48/48 | 0.518 | 0.412–0.626 | 58.30 | 0.523 | 0.886 | 0.872 | 0.563 | 0.738 |
| Ours P3a, 3 context windows, 6 scales | 48/48 | 0.509 | 0.414–0.606 | 63.62 | 0.510 | 0.890 | 0.865 | 0.553 | 0.774 |
| Ours P4, real corpus only, 4 random references, 6 scales | 48/48 | 0.502 | 0.405–0.602 | 65.37 | 0.491 | 0.866 | 0.842 | 0.539 | 0.717 |
| Ours P1, previous-window reference, 6 scales | 48/48 | 0.501 | 0.411–0.595 | 63.76 | 0.494 | 0.901 | 0.874 | 0.541 | 0.756 |
| Ours P1, prefix reference, 6 scales | 48/48 | 0.499 | 0.401–0.597 | 61.64 | 0.497 | 0.880 | 0.850 | 0.535 | 0.734 |
| Ours P1, no reference, 6 scales | 48/48 | 0.487 | 0.395–0.586 | 64.95 | 0.479 | 0.869 | 0.844 | 0.538 | 0.759 |
| Ours P3b, 3 context windows, wider prior, 6 scales | 48/48 | 0.484 | 0.391–0.578 | 66.80 | 0.496 | 0.873 | 0.852 | 0.556 | 0.797 |
| Time-RCD (zero-shot) | 48/48 | 0.481 | 0.377–0.586 | 62.39 | 0.476 | 0.894 | 0.858 | 0.515 | 0.705 |
| Ours P3b, no reference, wider prior, 6 scales | 48/48 | 0.474 | 0.385–0.571 | 67.07 | 0.470 | 0.866 | 0.839 | 0.524 | 0.767 |
| Ours P2, previous-window reference, 6 scales | 48/48 | 0.442 | 0.347–0.536 | 74.85 | 0.435 | 0.850 | 0.827 | 0.490 | 0.688 |
| Ours P2, prefix reference, 6 scales | 48/48 | 0.422 | 0.318–0.526 | 73.83 | 0.416 | 0.807 | 0.783 | 0.460 | 0.625 |
| Ours P2, no reference, 6 scales | 48/48 | 0.419 | 0.319–0.523 | 75.71 | 0.360 | 0.807 | 0.764 | 0.413 | 0.609 |
| POLY | 48/48 | 0.391 | 0.304–0.481 | 62.57 | 0.328 | 0.762 | 0.723 | 0.383 | 0.512 |
| TSPulse (zero-shot) | 48/48 | 0.386 | 0.296–0.482 | 68.99 | 0.296 | 0.807 | 0.763 | 0.367 | 0.531 |
| Ours P10a, P7a prior, 14M-parameter model, learning rate 1e-3 (did not train), 4 random references, 6 scales | 48/48 | 0.383 | 0.287–0.477 | 76.62 | 0.348 | 0.830 | 0.791 | 0.407 | 0.576 |
| KShapeAD | 47/48 | 0.371 | 0.258–0.489 | 73.66 | 0.309 | 0.723 | 0.687 | 0.338 | 0.486 |
| Ours P1, no reference, 1 scale | 48/48 | 0.363 | 0.270–0.460 | 78.32 | 0.321 | 0.796 | 0.752 | 0.378 | 0.658 |
| Ours P1, previous-window reference, 1 scale | 48/48 | 0.342 | 0.262–0.425 | 80.13 | 0.307 | 0.843 | 0.804 | 0.377 | 0.689 |
| Sub-PCA | 48/48 | 0.326 | 0.232–0.418 | 71.74 | 0.295 | 0.740 | 0.695 | 0.343 | 0.517 |
| Ours P1, prefix reference, 1 scale | 48/48 | 0.326 | 0.236–0.420 | 82.91 | 0.301 | 0.800 | 0.761 | 0.362 | 0.606 |
| Moving variance (96) | 48/48 | 0.321 | 0.231–0.412 | 75.36 | 0.263 | 0.738 | 0.670 | 0.322 | 0.470 |
| SR | 48/48 | 0.310 | 0.218–0.408 | 82.01 | 0.321 | 0.787 | 0.702 | 0.362 | 0.800 |
| Squared difference | 48/48 | 0.272 | 0.187–0.364 | 83.84 | 0.265 | 0.718 | 0.637 | 0.331 | 0.769 |
| Random score | 48/48 | 0.084 | 0.042–0.134 | 93.47 | 0.036 | 0.652 | 0.493 | 0.069 | 0.422 |

## Cost (detector run only, this machine)

| Detector | Total s | Mean s per series | Points per s | Peak GPU MB | Parallel workers |
|---|---|---|---|---|---|
| Ours, mean of four models, frozen inference | 238.8 | 4.97 | 9478 | 537 | [1] |
| Ours, mean of four models, frozen inference + prefix calibration + RMS over channels | 71.3 | 1.49 | 31724 | 537 | [1] |
| Ablation of the frozen single model: prior with label margins, without frequent outliers | 18.3 | 0.38 | 123598 | 507 | [1] |
| Ours, mean of three P9c seeds and the P12a model, best inference | 73.7 | 1.54 | 30697 | 537 | [1] |
| Ours, single model (seed 2), frozen inference + prefix calibration + RMS over channels | 18.3 | 0.38 | 123818 | 507 | [1] |
| Ours P9c seed 2, prefix references by minimum, fallback 25th percentile, both poolings | 19.3 | 0.40 | 117458 | 506 | [1] |
| Ours P9c seed 2, 10th percentile over 16 references, mean and extremum pooling, 6 scales | 20.8 | 0.43 | 108565 | 506 | [1] |
| Ablation of the frozen single model: mean of three models (seeds 0, 1, 2) | 53.6 | 1.12 | 42188 | 527 | [1] |
| Ours P9c seed 2, 16 references by minimum, mean and extremum pooling, 6 scales | 18.8 | 0.39 | 120455 | 506 | [1] |
| Ours, mean of three training seeds (P9c prior), best inference | 55.2 | 1.15 | 40970 | 527 | [1] |
| Ours P9c, 10th percentile over 16 references, mean and extremum pooling, 6 scales | 60.2 | 1.25 | 37619 | 506 | [1] |
| Ours, single model (seed 0), frozen inference + prefix calibration + RMS over channels | 18.4 | 0.38 | 123072 | 507 | [1] |
| Ablation of the frozen single model: two-valued channels scored | 18.1 | 0.38 | 125065 | 507 | [1] |
| Ours, single model (seed 0), frozen inference | 30.3 | 0.63 | 74674 | 506 | [1] |
| Ours P9c, 16 references by minimum, mean and extremum pooling, 6 scales | 53.4 | 1.11 | 42410 | 506 | [1] |
| Ablation of the frozen single model: mean of two models (seeds 0, 1) | 36.1 | 0.75 | 62715 | 517 | [1] |
| Ours, single model (seed 0), frozen inference with nearest prefix windows as references | 19.0 | 0.40 | 118838 | 506 | [1] |
| Ours P9c, 16 prefix references by minimum (random fallback: minimum), both poolings | 19.0 | 0.40 | 118957 | 506 | [1] |
| Ours P9c, 16 prefix references by minimum (random fallback: 25th percentile), both poolings | 29.5 | 0.61 | 76775 | 506 | [1] |
| Ablation of the frozen single model: prefix not trusted | 18.4 | 0.38 | 123248 | 507 | [1] |
| Ablation of the frozen single model: references combined by mean instead of minimum | 18.6 | 0.39 | 121784 | 507 | [1] |
| Ours P9c, 25th percentile over 16 references, mean and extremum pooling, 6 scales | 60.3 | 1.26 | 37543 | 506 | [1] |
| Ablation of the frozen single model: no training prefix: 16 random windows of the series as references (25th percentile), no calibration | 18.4 | 0.38 | 123112 | 507 | [1] |
| Syntropic (prefix statistics + Time-RCD) | 70.9 | 1.48 | 31904 | 3167 | [1] |
| Ours P12a (with intermittent activity), prefix references by minimum, fallback 25th percentile, both poolings | 19.2 | 0.40 | 118151 | 506 | [1] |
| Ours, single model (intermittent-activity prior), frozen inference + prefix calibration + RMS over channels | 18.5 | 0.39 | 122121 | 507 | [1] |
| Ablation of the frozen single model: mean pooling only | 11.4 | 0.24 | 198796 | 507 | [1] |
| Ablation of the frozen single model: 4 prefix references | 5.5 | 0.11 | 411715 | 477 | [1] |
| Ours P9c, 16 prefix references by minimum (random fallback: mean), both poolings | 18.7 | 0.39 | 121302 | 506 | [1] |
| Ours P7a, label margins always and up to 128, 4 random references, 6 scales | 9.1 | 0.19 | 249949 | 477 | [1] |
| Ours P9c, training seed 2, 16 random references, 6 scales | 12.1 | 0.25 | 187572 | 506 | [1] |
| Ablation of the frozen single model: 14M-parameter model on the mixture prior | 36.1 | 0.75 | 62712 | 1008 | [1] |
| Ablation of the frozen single model: resolutions 1 to 8 | 15.0 | 0.31 | 150446 | 507 | [1] |
| Ours P9c, mean and extremum-preserving pooling, 4 random references, 6 scales | 14.8 | 0.31 | 152454 | 477 | [1] |
| Ours P9c, 16 random references combined by minimum, 6 scales | 31.8 | 0.66 | 71058 | 506 | [1] |
| Ours, single model (seed 1), frozen inference + prefix calibration + RMS over channels | 18.4 | 0.38 | 123297 | 507 | [1] |
| Ours, one 14M model on the mixture prior, frozen inference | 50.6 | 1.06 | 44682 | 1008 | [1] |
| Ours P9c seed 1, 10th percentile over 16 references, mean and extremum pooling, 6 scales | 19.5 | 0.41 | 115903 | 506 | [1] |
| Ours P9c seed 1, prefix references by minimum, fallback 25th percentile, both poolings | 18.8 | 0.39 | 120328 | 506 | [1] |
| Ours P9c, 16 random references, 6 scales | 11.5 | 0.24 | 196738 | 506 | [1] |
| Ablation of the frozen single model: 1 prefix reference | 2.2 | 0.05 | 1006930 | 469 | [1] |
| Ours P9c, training seed 2, 4 random references, 6 scales | 3.6 | 0.07 | 634542 | 477 | [1] |
| Ours P9c, extremum-preserving pooling, 4 random references, 6 scales | 8.8 | 0.18 | 257110 | 477 | [1] |
| Ours P14b, margins 1-128 and outliers in 30% of series, 4 random references, 6 scales | 3.7 | 0.08 | 614379 | 477 | [1] |
| Ours P9c, P7a prior and frequent outliers, 4 random references, 6 scales | 4.0 | 0.08 | 567853 | 477 | [1] |
| Ours P14c (14M), prefix references by minimum, fallback 25th percentile, both poolings | 36.4 | 0.76 | 62250 | 1008 | [1] |
| Ours P12a, candidate prior (margins, outliers, fast intermittent activity), one reference window, 4 random draws, 6 scales | 3.5 | 0.07 | 645406 | 477 | [1] |
| Ours P9c seed 1, 16 references by minimum, mean and extremum pooling, 6 scales | 59.7 | 1.24 | 37906 | 506 | [1] |
| Ours P7a, training seed 1, 4 random references, 6 scales | 3.5 | 0.07 | 640780 | 477 | [1] |
| Ours P6c, label margins always and up to 32, 4 random references, 6 scales | 3.5 | 0.07 | 647503 | 477 | [1] |
| Ours P9a, P7a prior and piecewise-constant levels, 4 random references, 6 scales | 15.8 | 0.33 | 143148 | 477 | [1] |
| Ours P7b, label margins always, 4 to 64, 4 random references, 6 scales | 9.7 | 0.20 | 233476 | 477 | [1] |
| Ours P14c, P14a prior with the 14M model, 4 random references, 6 scales | 9.5 | 0.20 | 238435 | 977 | [1] |
| Ours P8b, P7a prior, 60-minute training, 4 random references, 6 scales | 3.6 | 0.07 | 635987 | 477 | [1] |
| Ours P10b, P7a prior, 14M-parameter model, learning rate 3e-4, 4 random references, 6 scales | 6.5 | 0.14 | 346356 | 977 | [1] |
| Ours P9c, training seed 1, 16 random references, 6 scales | 11.6 | 0.24 | 195488 | 506 | [1] |
| Ours P14a, margins 1-32 and frequent outliers, 4 random references, 6 scales | 4.0 | 0.08 | 562501 | 477 | [1] |
| Ours P6c, training seed 1, 4 random references, 6 scales | 3.6 | 0.07 | 636772 | 477 | [1] |
| Ours P12b, candidate prior, three reference windows read jointly, 4 random draws, 6 scales | 4.9 | 0.10 | 461673 | 911 | [1] |
| Ours P7c, label margins always and up to 32, frequent outliers, 4 random references, 6 scales | 3.6 | 0.08 | 620117 | 477 | [1] |
| Ours P9c, training seed 1, 4 random references, 6 scales | 3.5 | 0.07 | 644773 | 477 | [1] |
| The same ablation retrained on the current generator with the step budget of the frozen model (64,000 steps) | 18.5 | 0.39 | 122328 | 507 | [1] |
| Ours P6a, label margins always, 4 random references, 6 scales | 9.4 | 0.20 | 241294 | 477 | [1] |
| Ours P9b, P7a prior and intermittent activity, 4 random references, 6 scales | 9.1 | 0.19 | 247324 | 477 | [1] |
| Ours P11a, P7a prior and fast intermittent activity, 4 random references, 6 scales | 3.5 | 0.07 | 644486 | 477 | [1] |
| Ours P6b, label margins up to 32, 4 random references, 6 scales | 9.6 | 0.20 | 235322 | 477 | [1] |
| Ablation of the frozen single model: base prior (no label margins, no frequent outliers) | 18.3 | 0.38 | 123667 | 507 | [1] |
| Ours P5a, label margins, 4 random references, 6 scales | 9.0 | 0.19 | 250529 | 477 | [1] |
| Ours P5c, label margins and persistent changes, 4 random references, 6 scales | 3.6 | 0.07 | 637198 | 477 | [1] |
| Ours P1, 4 random references, 6 scales | 9.2 | 0.19 | 246707 | 477 | [1] |
| Ours P4, synthetic only, 4 random references, 6 scales | 3.5 | 0.07 | 646264 | 477 | [1] |
| Ours P4, half real corpus, 4 random references, 6 scales | 3.5 | 0.07 | 644765 | 477 | [1] |
| Ours P5b, persistent changes, 4 random references, 6 scales | 8.9 | 0.19 | 254734 | 477 | [1] |
| Ours P1, 1 random reference, 6 scales | 1.5 | 0.03 | 1503186 | 469 | [1] |
| Ablation of the frozen single model: native resolution only | 4.5 | 0.09 | 506171 | 507 | [1] |
| Ours P3a, 3 context windows, 6 scales | 2.9 | 0.06 | 783817 | 906 | [1] |
| Ours P4, real corpus only, 4 random references, 6 scales | 3.5 | 0.07 | 643763 | 477 | [1] |
| Ours P1, previous-window reference, 6 scales | 1.5 | 0.03 | 1515221 | 469 | [1] |
| Ours P1, prefix reference, 6 scales | 1.5 | 0.03 | 1493560 | 469 | [1] |
| Ours P1, no reference, 6 scales | 1.4 | 0.03 | 1666839 | 229 | [1] |
| Ours P3b, 3 context windows, wider prior, 6 scales | 2.9 | 0.06 | 789054 | 906 | [1] |
| Time-RCD (zero-shot) | 100.7 | 2.10 | 22469 | 3167 | [1] |
| Ours P3b, no reference, wider prior, 6 scales | 1.4 | 0.03 | 1664533 | 231 | [1] |
| Ours P2, previous-window reference, 6 scales | 1.5 | 0.03 | 1500888 | 469 | [1] |
| Ours P2, prefix reference, 6 scales | 1.5 | 0.03 | 1496573 | 469 | [1] |
| Ours P2, no reference, 6 scales | 1.4 | 0.03 | 1668788 | 229 | [1] |
| POLY | 18.5 | 0.39 | 122401 | – | [8] |
| TSPulse (zero-shot) | 845.7 | 17.62 | 2676 | 204 | [1] |
| Ours P10a, P7a prior, 14M-parameter model, learning rate 1e-3 (did not train), 4 random references, 6 scales | 6.6 | 0.14 | 342614 | 977 | [1] |
| KShapeAD | 3459.9 | 73.62 | 654 | – | [8] |
| Ours P1, no reference, 1 scale | 0.9 | 0.02 | 2527591 | 229 | [1] |
| Ours P1, previous-window reference, 1 scale | 1.0 | 0.02 | 2271124 | 469 | [1] |
| Sub-PCA | 61.1 | 1.27 | 37014 | – | [8] |
| Ours P1, prefix reference, 1 scale | 1.0 | 0.02 | 2292943 | 469 | [1] |
| Moving variance (96) | 0.1 | 0.00 | 34242613 | – | [8] |
| SR | 6.3 | 0.13 | 359409 | – | [8] |
| Squared difference | 0.0 | 0.00 | 80453521 | – | [8] |
| Random score | 0.0 | 0.00 | 223703985 | – | [8] |
