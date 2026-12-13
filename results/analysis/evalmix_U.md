<!-- Rendered from evalmix_U.json; regenerate, do not edit. -->

# Estimated VUS-PR on the TSB-AD-U evaluation mix

Per-dataset means from the spare split (UCR, YAHOO, WSD, Stock) or the tuning split (all others), weighted by evaluation counts. Datasets with one or two tuning series make the estimate noisy (about 0.01).

| Detector | Estimate | Published evaluation mean | Tuning (48) | Spare (472) |
|---|---|---|---|---|
| Ours, one model distilled from the four (half teachers, half labels), frozen inference settings | 0.694 |  | 0.666 | 0.738 |
| Ours, mean of four models, frozen inference | 0.692 |  | 0.685 | 0.738 |
| Ours, mean of four models, frozen inference + prefix calibration + RMS over channels | 0.691 |  | 0.685 | 0.735 |
| Ours, single model (seed 2), frozen inference + prefix calibration + RMS over channels | 0.688 |  | 0.674 | 0.724 |
| Ours, one model distilled from the four (teachers only), frozen inference settings | 0.687 |  | 0.669 | 0.728 |
| Ours, one model distilled from the four (half teachers, half labels), student seed 4 | 0.685 |  | 0.686 | 0.731 |
| Ours, mean of three P9c seeds and the P12a model, best inference | 0.684 |  | 0.683 | 0.729 |
| Ours, one 14M model on the mixture prior, frozen inference | 0.679 |  | 0.641 | 0.730 |
| Ours P9c seed 2, prefix references by minimum, fallback 25th percentile, both poolings | 0.678 |  | 0.669 | 0.713 |
| Ours, single model (seed 0), frozen inference | 0.675 |  | 0.657 | 0.724 |
| Ours, single model (seed 0), frozen inference + prefix calibration + RMS over channels | 0.674 |  | 0.657 | 0.721 |
| Syntropic (prefix statistics + Time-RCD) | 0.673 | 0.669 | 0.653 | 0.683 |
| Ours, mean of three training seeds (P9c prior), best inference | 0.671 |  | 0.659 | 0.720 |
| Ours, single model (intermittent-activity prior), frozen inference + prefix calibration + RMS over channels | 0.666 |  | 0.651 | 0.713 |
| Ours P9c, 16 prefix references by minimum (random fallback: 25th percentile), both poolings | 0.666 |  | 0.655 | 0.714 |
| Ours, single model (seed 3, intermittent-activity prior; control for the distilled model) | 0.664 |  | 0.634 | 0.714 |
| Ours, single model (seed 1), frozen inference + prefix calibration + RMS over channels | 0.663 |  | 0.641 | 0.713 |
| Ours P14c (14M), prefix references by minimum, fallback 25th percentile, both poolings | 0.661 |  | 0.624 | 0.725 |
| Ours P12a (with intermittent activity), prefix references by minimum, fallback 25th percentile, both poolings | 0.661 |  | 0.652 | 0.709 |
| Ours P9c, 25th percentile over 16 references, mean and extremum pooling, 6 scales | 0.657 |  | 0.653 | 0.700 |
| Ours P9c, mean and extremum-preserving pooling, 4 random references, 6 scales | 0.655 |  | 0.642 | 0.697 |
| Ours P9c seed 1, prefix references by minimum, fallback 25th percentile, both poolings | 0.654 |  | 0.639 | 0.706 |
| Ours P9c, 16 references by minimum, mean and extremum pooling, 6 scales | 0.641 |  | 0.657 | 0.717 |
| Ours P9c, P7a prior and frequent outliers, 4 random references, 6 scales | 0.628 |  | 0.626 | 0.670 |
| Ours P7a, label margins always and up to 128, 4 random references, 6 scales | 0.614 |  | 0.646 | 0.600 |
| Ours P1, 4 random references, 6 scales | 0.549 |  | 0.543 | 0.581 |
| Time-RCD (zero-shot) | 0.510 | 0.522 | 0.481 | 0.570 |

## By dataset

| Dataset | Evaluation series | From | syntropic | time_rcd | p1_rand4_ms | p7a_ms | p9c_ms | p9c_b_ms | p9c_min16_b | p9c_q25_b | p9c_tr_min_q25 | p9c_s1_tr | p9c_s2_tr | p12a_tr | p14c_tr | avg_seeds | avg_priors | f_s0 | f_avg | f_big | f2_s0 | f2_avg | f2_s1 | f2_s2 | f2_gate | f2_seed3 | f2_dist | f2_dist_half | f2_dist_half_s4 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| UCR | 70 | spare (152) | 0.400 | 0.270 | 0.351 | 0.436 | 0.446 | 0.437 | 0.487 | 0.445 | 0.480 | 0.460 | 0.472 | 0.497 | 0.497 | 0.475 | 0.489 | 0.505 | 0.513 | 0.553 | 0.498 | 0.505 | 0.480 | 0.500 | 0.514 | 0.522 | 0.493 | 0.528 | 0.513 |
| SMD | 33 | tuning (5) | 0.897 | 0.476 | 0.740 | 0.927 | 0.924 | 0.923 | 0.930 | 0.929 | 0.930 | 0.921 | 0.921 | 0.921 | 0.913 | 0.923 | 0.923 | 0.930 | 0.923 | 0.916 | 0.927 | 0.922 | 0.923 | 0.922 | 0.921 | 0.914 | 0.923 | 0.922 | 0.920 |
| YAHOO | 30 | spare (224) | 0.908 | 0.899 | 0.800 | 0.759 | 0.901 | 0.914 | 0.922 | 0.912 | 0.912 | 0.908 | 0.916 | 0.885 | 0.919 | 0.926 | 0.930 | 0.912 | 0.930 | 0.890 | 0.912 | 0.930 | 0.908 | 0.916 | 0.885 | 0.881 | 0.924 | 0.921 | 0.919 |
| Exathlon | 30 | tuning (2) | 0.998 | 0.947 | 0.928 | 0.888 | 0.888 | 0.906 | 0.822 | 0.901 | 0.923 | 0.891 | 0.933 | 0.907 | 0.951 | 0.919 | 0.923 | 0.954 | 0.952 | 0.922 | 0.959 | 0.958 | 0.928 | 0.962 | 0.933 | 0.957 | 0.959 | 0.941 | 0.909 |
| OPPORTUNITY | 27 | tuning (2) | 0.938 | 0.922 | 0.634 | 0.583 | 0.571 | 0.856 | 0.516 | 0.793 | 0.793 | 0.718 | 0.908 | 0.972 | 0.799 | 0.797 | 0.887 | 0.793 | 0.887 | 0.979 | 0.793 | 0.887 | 0.718 | 0.908 | 0.972 | 0.976 | 0.917 | 0.967 | 0.962 |
| NAB | 23 | tuning (5) | 0.600 | 0.395 | 0.359 | 0.595 | 0.482 | 0.437 | 0.497 | 0.468 | 0.469 | 0.582 | 0.571 | 0.421 | 0.414 | 0.532 | 0.527 | 0.470 | 0.528 | 0.390 | 0.470 | 0.528 | 0.582 | 0.572 | 0.421 | 0.449 | 0.521 | 0.544 | 0.522 |
| WSD | 20 | spare (86) | 0.610 | 0.246 | 0.424 | 0.488 | 0.472 | 0.598 | 0.598 | 0.601 | 0.619 | 0.621 | 0.622 | 0.628 | 0.628 | 0.623 | 0.636 | 0.628 | 0.643 | 0.630 | 0.627 | 0.643 | 0.627 | 0.631 | 0.624 | 0.621 | 0.641 | 0.638 | 0.637 |
| SVDB | 18 | tuning (2) | 0.449 | 0.193 | 0.439 | 0.438 | 0.432 | 0.422 | 0.437 | 0.432 | 0.420 | 0.478 | 0.396 | 0.399 | 0.508 | 0.462 | 0.472 | 0.438 | 0.486 | 0.451 | 0.451 | 0.483 | 0.498 | 0.426 | 0.407 | 0.447 | 0.463 | 0.461 | 0.501 |
| SMAP | 17 | tuning (2) | 0.926 | 0.892 | 0.924 | 0.968 | 0.974 | 0.969 | 0.967 | 0.969 | 0.954 | 0.936 | 0.937 | 0.923 | 0.959 | 0.940 | 0.940 | 0.954 | 0.940 | 0.940 | 0.954 | 0.940 | 0.936 | 0.937 | 0.923 | 0.935 | 0.949 | 0.962 | 0.951 |
| IOPS | 15 | tuning (2) | 0.352 | 0.256 | 0.145 | 0.174 | 0.164 | 0.188 | 0.241 | 0.199 | 0.184 | 0.180 | 0.187 | 0.286 | 0.158 | 0.181 | 0.224 | 0.184 | 0.224 | 0.217 | 0.185 | 0.224 | 0.178 | 0.186 | 0.300 | 0.241 | 0.217 | 0.222 | 0.238 |
| TODS | 13 | tuning (2) | 0.963 | 0.970 | 0.890 | 0.905 | 0.944 | 0.964 | 0.960 | 0.967 | 0.967 | 0.940 | 0.968 | 0.935 | 0.975 | 0.962 | 0.961 | 0.967 | 0.961 | 0.972 | 0.967 | 0.961 | 0.940 | 0.968 | 0.935 | 0.931 | 0.965 | 0.963 | 0.957 |
| Stock | 8 | spare (10) | 0.563 | 0.541 | 0.489 | 0.502 | 0.611 | 0.640 | 0.670 | 0.655 | 0.655 | 0.637 | 0.643 | 0.672 | 0.669 | 0.645 | 0.653 | 0.655 | 0.653 | 0.694 | 0.655 | 0.653 | 0.637 | 0.643 | 0.672 | 0.685 | 0.658 | 0.673 | 0.667 |
| LTDB | 8 | tuning (1) | 0.449 | 0.268 | 0.547 | 0.563 | 0.565 | 0.600 | 0.479 | 0.568 | 0.568 | 0.561 | 0.571 | 0.447 | 0.725 | 0.580 | 0.557 | 0.568 | 0.557 | 0.493 | 0.568 | 0.557 | 0.561 | 0.571 | 0.447 | 0.497 | 0.557 | 0.492 | 0.546 |
| MGAB | 8 | tuning (1) | 0.131 | 0.025 | 0.040 | 0.022 | 0.042 | 0.024 | 0.035 | 0.031 | 0.031 | 0.020 | 0.024 | 0.022 | 0.045 | 0.027 | 0.028 | 0.032 | 0.029 | 0.021 | 0.033 | 0.027 | 0.022 | 0.030 | 0.023 | 0.017 | 0.021 | 0.023 | 0.020 |
| NEK | 8 | tuning (1) | 0.894 | 0.372 | 0.401 | 0.736 | 0.888 | 0.883 | 0.881 | 0.927 | 0.927 | 0.802 | 0.870 | 0.642 | 0.815 | 0.883 | 0.891 | 0.927 | 0.891 | 0.658 | 0.927 | 0.891 | 0.802 | 0.870 | 0.642 | 0.267 | 0.899 | 0.914 | 0.753 |
| MSL | 7 | tuning (2) | 0.718 | 0.089 | 0.474 | 0.944 | 0.912 | 0.740 | 0.919 | 0.838 | 0.841 | 0.735 | 0.916 | 0.657 | 0.227 | 0.916 | 0.880 | 0.841 | 0.880 | 0.674 | 0.841 | 0.880 | 0.735 | 0.916 | 0.657 | 0.545 | 0.774 | 0.571 | 0.576 |
| MITDB | 7 | tuning (1) | 0.111 | 0.013 | 0.014 | 0.036 | 0.028 | 0.031 | 0.049 | 0.032 | 0.036 | 0.034 | 0.033 | 0.045 | 0.040 | 0.034 | 0.036 | 0.036 | 0.037 | 0.043 | 0.031 | 0.034 | 0.030 | 0.033 | 0.038 | 0.042 | 0.033 | 0.032 | 0.039 |
| SED | 2 | tuning (1) | 0.942 | 0.484 | 0.969 | 0.941 | 0.939 | 0.955 | 0.888 | 0.939 | 0.942 | 0.939 | 0.932 | 0.425 | 0.991 | 0.942 | 0.944 | 0.942 | 0.944 | 0.813 | 0.935 | 0.943 | 0.920 | 0.925 | 0.255 | 0.626 | 0.944 | 0.957 | 0.955 |
| TAO | 2 | tuning (1) | 0.574 | 0.556 | 0.267 | 0.293 | 0.810 | 0.893 | 0.934 | 0.919 | 0.919 | 0.882 | 0.890 | 0.971 | 0.901 | 0.894 | 0.923 | 0.919 | 0.923 | 0.971 | 0.919 | 0.923 | 0.882 | 0.890 | 0.971 | 0.985 | 0.917 | 0.963 | 0.970 |
