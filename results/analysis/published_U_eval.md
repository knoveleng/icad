<!-- Rendered from published_U_eval.json; regenerate, do not edit. -->

# TSB-AD-U evaluation split: ours against the published per-series results

Mean VUS-PR over the 350 evaluation series and over the 334 distinct ones (series whose values equal a tuning series or an earlier evaluation series removed). Published numbers are the authors' own; * marks a leaderboard entry. The 16 best methods are shown.

| Method | All series | 95% CI | Distinct series | n | Average rank |
|---|---|---|---|---|---|
| Post-hoc variant: mean of four models, prefix and later data scored apart + alignment | 0.722 | 0.692–0.753 | 0.712 | 350 | 7.62 |
| Ours, one model distilled from the four (half teachers, half labels), student seed 4 | 0.722 | 0.691–0.752 | 0.712 | 350 | 7.94 |
| Ours, mean of four models, frozen inference + prefix calibration + RMS over channels | 0.718 | 0.688–0.750 | 0.708 | 350 | 7.73 |
| Post-evaluation variant: mean of four models, channels with fewer than 32 distinct values left out | 0.718 | 0.688–0.750 | 0.708 | 350 | 7.73 |
| Ours, one model distilled from the four (half teachers, half labels), frozen inference settings | 0.715 | 0.685–0.747 | 0.705 | 350 | 8.12 |
| Post-hoc variant: single model, prefix and later data scored apart + alignment | 0.697 | 0.665–0.730 | 0.685 | 350 | 8.37 |
| Ours, single model (seed 0), frozen inference + prefix calibration + RMS over channels | 0.694 | 0.662–0.728 | 0.681 | 350 | 8.35 |
| Post-evaluation variant: single model (seed 0), channels with fewer than 32 distinct values left out | 0.694 | 0.662–0.728 | 0.681 | 350 | 8.35 |
| CHARM* | 0.678 |  | 0.665 | 350 | 8.86 |
| Syntropic* | 0.669 |  | 0.655 | 350 | 8.70 |
| VERITY* | 0.606 |  | 0.589 | 350 | 10.23 |
| TimeRCD_MAFT* | 0.586 |  | 0.567 | 350 | 11.31 |
| TSPulse (FT)* | 0.552 |  | 0.534 | 350 | 12.61 |
| Time_RCD* | 0.522 |  | 0.505 | 350 | 14.03 |
| TSPulse (ZS)* | 0.480 |  | 0.460 | 350 | 16.53 |
| StreamVAE* | 0.451 |  | 0.427 | 350 | 17.50 |

Average rank over series (1 = best): published methods are ranked among themselves; each entry of ours is ranked among the published methods plus itself, where the best published rank is 9.29 (Syntropic*) next to Ours, mean of four models, frozen inference + prefix calibration + RMS over channels; 9.26 (Syntropic*) next to Ours, single model (seed 0), frozen inference + prefix calibration + RMS over channels; 9.29 (Syntropic*) next to Post-evaluation variant: mean of four models, channels with fewer than 32 distinct values left out; 9.26 (Syntropic*) next to Post-evaluation variant: single model (seed 0), channels with fewer than 32 distinct values left out; 9.29 (Syntropic*) next to Ours, one model distilled from the four (half teachers, half labels), frozen inference settings; 9.28 (Syntropic*) next to Ours, one model distilled from the four (half teachers, half labels), student seed 4; 9.31 (Syntropic*) next to Post-hoc variant: mean of four models, prefix and later data scored apart + alignment; 9.27 (Syntropic*) next to Post-hoc variant: single model, prefix and later data scored apart + alignment.

## Ours, mean of four models, frozen inference + prefix calibration + RMS over channels: paired differences

Difference in VUS-PR per series (ours minus theirs), 95% bootstrap interval over series, Wilcoxon signed-rank p-value; a win or loss is a difference beyond 0.01.

| Against | Difference | 95% CI | p | Wins / losses | Difference, distinct | 95% CI | p |
|---|---|---|---|---|---|---|---|
| CHARM* | +0.041 | +0.014 to +0.069 | 0.0215 | 160 / 135 | +0.043 | +0.016 to +0.070 | 0.0202 |
| Syntropic* | +0.049 | +0.021 to +0.075 | 0.0006 | 174 / 119 | +0.053 | +0.026 to +0.080 | 0.0003 |
| VERITY* | +0.112 | +0.081 to +0.144 | 0.0000 | 199 / 103 | +0.119 | +0.087 to +0.151 | 0.0000 |
| TimeRCD_MAFT* | +0.133 | +0.101 to +0.166 | 0.0000 | 207 / 95 | +0.140 | +0.109 to +0.176 | 0.0000 |
| TSPulse (FT)* | +0.167 | +0.133 to +0.199 | 0.0000 | 232 / 69 | +0.173 | +0.141 to +0.207 | 0.0000 |

## Ours, mean of four models, frozen inference + prefix calibration + RMS over channels: by dataset, against CHARM*

Contribution is the dataset's share of the difference of the two means (series count x difference / all series).

| Dataset | Series | Ours | Theirs | Difference | Contribution |
|---|---|---|---|---|---|
| UCR | 70 | 0.551 | 0.491 | +0.060 | +0.012 |
| SMD | 33 | 0.871 | 0.838 | +0.033 | +0.003 |
| Exathlon | 30 | 0.944 | 0.963 | -0.019 | -0.002 |
| YAHOO | 30 | 0.892 | 0.736 | +0.156 | +0.013 |
| OPPORTUNITY | 27 | 0.861 | 0.747 | +0.115 | +0.009 |
| NAB | 23 | 0.607 | 0.727 | -0.119 | -0.008 |
| WSD | 20 | 0.645 | 0.668 | -0.023 | -0.001 |
| SVDB | 18 | 0.656 | 0.692 | -0.036 | -0.002 |
| SMAP | 17 | 0.899 | 0.866 | +0.033 | +0.002 |
| IOPS | 15 | 0.679 | 0.457 | +0.223 | +0.010 |
| TODS | 13 | 0.878 | 0.728 | +0.150 | +0.006 |
| LTDB | 8 | 0.603 | 0.623 | -0.021 | -0.000 |
| MGAB | 8 | 0.013 | 0.222 | -0.209 | -0.005 |
| NEK | 8 | 0.826 | 0.659 | +0.167 | +0.004 |
| Stock | 8 | 0.696 | 0.705 | -0.008 | -0.000 |
| MITDB | 7 | 0.532 | 0.482 | +0.049 | +0.001 |
| MSL | 7 | 0.614 | 0.580 | +0.034 | +0.001 |
| SED | 2 | 0.883 | 0.989 | -0.107 | -0.001 |
| TAO | 2 | 0.903 | 0.886 | +0.017 | +0.000 |
| CATSv2 | 1 | 0.274 | 0.317 | -0.043 | -0.000 |
| Daphnet | 1 | 0.362 | 0.561 | -0.198 | -0.001 |
| Power | 1 | 0.688 | 0.275 | +0.413 | +0.001 |
| SWaT | 1 | 0.260 | 0.444 | -0.184 | -0.001 |

## Ours, single model (seed 0), frozen inference + prefix calibration + RMS over channels: paired differences

Difference in VUS-PR per series (ours minus theirs), 95% bootstrap interval over series, Wilcoxon signed-rank p-value; a win or loss is a difference beyond 0.01.

| Against | Difference | 95% CI | p | Wins / losses | Difference, distinct | 95% CI | p |
|---|---|---|---|---|---|---|---|
| CHARM* | +0.016 | -0.012 to +0.045 | 0.3757 | 152 / 143 | +0.016 | -0.011 to +0.044 | 0.4105 |
| Syntropic* | +0.025 | -0.005 to +0.053 | 0.0616 | 169 / 135 | +0.026 | -0.003 to +0.055 | 0.0576 |
| VERITY* | +0.088 | +0.056 to +0.121 | 0.0000 | 194 / 108 | +0.093 | +0.061 to +0.125 | 0.0000 |
| TimeRCD_MAFT* | +0.108 | +0.075 to +0.142 | 0.0000 | 199 / 102 | +0.114 | +0.081 to +0.150 | 0.0000 |
| TSPulse (FT)* | +0.142 | +0.110 to +0.173 | 0.0000 | 226 / 77 | +0.147 | +0.114 to +0.179 | 0.0000 |

## Ours, single model (seed 0), frozen inference + prefix calibration + RMS over channels: by dataset, against CHARM*

Contribution is the dataset's share of the difference of the two means (series count x difference / all series).

| Dataset | Series | Ours | Theirs | Difference | Contribution |
|---|---|---|---|---|---|
| UCR | 70 | 0.544 | 0.491 | +0.053 | +0.011 |
| SMD | 33 | 0.870 | 0.838 | +0.032 | +0.003 |
| Exathlon | 30 | 0.952 | 0.963 | -0.011 | -0.001 |
| YAHOO | 30 | 0.850 | 0.736 | +0.114 | +0.010 |
| OPPORTUNITY | 27 | 0.667 | 0.747 | -0.080 | -0.006 |
| NAB | 23 | 0.582 | 0.727 | -0.145 | -0.010 |
| WSD | 20 | 0.648 | 0.668 | -0.020 | -0.001 |
| SVDB | 18 | 0.643 | 0.692 | -0.049 | -0.003 |
| SMAP | 17 | 0.877 | 0.866 | +0.011 | +0.001 |
| IOPS | 15 | 0.670 | 0.457 | +0.214 | +0.009 |
| TODS | 13 | 0.885 | 0.728 | +0.157 | +0.006 |
| LTDB | 8 | 0.595 | 0.623 | -0.028 | -0.001 |
| MGAB | 8 | 0.014 | 0.222 | -0.208 | -0.005 |
| NEK | 8 | 0.839 | 0.659 | +0.180 | +0.004 |
| Stock | 8 | 0.698 | 0.705 | -0.007 | -0.000 |
| MITDB | 7 | 0.499 | 0.482 | +0.017 | +0.000 |
| MSL | 7 | 0.549 | 0.580 | -0.031 | -0.001 |
| SED | 2 | 0.927 | 0.989 | -0.062 | -0.000 |
| TAO | 2 | 0.887 | 0.886 | +0.001 | +0.000 |
| CATSv2 | 1 | 0.272 | 0.317 | -0.045 | -0.000 |
| Daphnet | 1 | 0.346 | 0.561 | -0.215 | -0.001 |
| Power | 1 | 0.696 | 0.275 | +0.421 | +0.001 |
| SWaT | 1 | 0.224 | 0.444 | -0.221 | -0.001 |

## Post-evaluation variant: mean of four models, channels with fewer than 32 distinct values left out: paired differences

Difference in VUS-PR per series (ours minus theirs), 95% bootstrap interval over series, Wilcoxon signed-rank p-value; a win or loss is a difference beyond 0.01.

| Against | Difference | 95% CI | p | Wins / losses | Difference, distinct | 95% CI | p |
|---|---|---|---|---|---|---|---|
| CHARM* | +0.041 | +0.014 to +0.069 | 0.0215 | 160 / 135 | +0.043 | +0.016 to +0.070 | 0.0202 |
| Syntropic* | +0.049 | +0.021 to +0.075 | 0.0006 | 174 / 119 | +0.053 | +0.026 to +0.080 | 0.0003 |
| VERITY* | +0.112 | +0.081 to +0.144 | 0.0000 | 199 / 103 | +0.119 | +0.087 to +0.151 | 0.0000 |
| TimeRCD_MAFT* | +0.133 | +0.101 to +0.166 | 0.0000 | 207 / 95 | +0.140 | +0.109 to +0.176 | 0.0000 |
| TSPulse (FT)* | +0.167 | +0.133 to +0.199 | 0.0000 | 232 / 69 | +0.173 | +0.141 to +0.207 | 0.0000 |

## Post-evaluation variant: mean of four models, channels with fewer than 32 distinct values left out: by dataset, against CHARM*

Contribution is the dataset's share of the difference of the two means (series count x difference / all series).

| Dataset | Series | Ours | Theirs | Difference | Contribution |
|---|---|---|---|---|---|
| UCR | 70 | 0.551 | 0.491 | +0.060 | +0.012 |
| SMD | 33 | 0.871 | 0.838 | +0.033 | +0.003 |
| Exathlon | 30 | 0.944 | 0.963 | -0.019 | -0.002 |
| YAHOO | 30 | 0.892 | 0.736 | +0.156 | +0.013 |
| OPPORTUNITY | 27 | 0.861 | 0.747 | +0.115 | +0.009 |
| NAB | 23 | 0.607 | 0.727 | -0.119 | -0.008 |
| WSD | 20 | 0.645 | 0.668 | -0.023 | -0.001 |
| SVDB | 18 | 0.656 | 0.692 | -0.036 | -0.002 |
| SMAP | 17 | 0.899 | 0.866 | +0.033 | +0.002 |
| IOPS | 15 | 0.679 | 0.457 | +0.223 | +0.010 |
| TODS | 13 | 0.878 | 0.728 | +0.150 | +0.006 |
| LTDB | 8 | 0.603 | 0.623 | -0.021 | -0.000 |
| MGAB | 8 | 0.013 | 0.222 | -0.209 | -0.005 |
| NEK | 8 | 0.826 | 0.659 | +0.167 | +0.004 |
| Stock | 8 | 0.696 | 0.705 | -0.008 | -0.000 |
| MITDB | 7 | 0.532 | 0.482 | +0.049 | +0.001 |
| MSL | 7 | 0.614 | 0.580 | +0.034 | +0.001 |
| SED | 2 | 0.883 | 0.989 | -0.107 | -0.001 |
| TAO | 2 | 0.903 | 0.886 | +0.017 | +0.000 |
| CATSv2 | 1 | 0.274 | 0.317 | -0.043 | -0.000 |
| Daphnet | 1 | 0.362 | 0.561 | -0.198 | -0.001 |
| Power | 1 | 0.688 | 0.275 | +0.413 | +0.001 |
| SWaT | 1 | 0.260 | 0.444 | -0.184 | -0.001 |

## Post-evaluation variant: single model (seed 0), channels with fewer than 32 distinct values left out: paired differences

Difference in VUS-PR per series (ours minus theirs), 95% bootstrap interval over series, Wilcoxon signed-rank p-value; a win or loss is a difference beyond 0.01.

| Against | Difference | 95% CI | p | Wins / losses | Difference, distinct | 95% CI | p |
|---|---|---|---|---|---|---|---|
| CHARM* | +0.016 | -0.012 to +0.045 | 0.3757 | 152 / 143 | +0.016 | -0.011 to +0.044 | 0.4105 |
| Syntropic* | +0.025 | -0.005 to +0.053 | 0.0616 | 169 / 135 | +0.026 | -0.003 to +0.055 | 0.0576 |
| VERITY* | +0.088 | +0.056 to +0.121 | 0.0000 | 194 / 108 | +0.093 | +0.061 to +0.125 | 0.0000 |
| TimeRCD_MAFT* | +0.108 | +0.075 to +0.142 | 0.0000 | 199 / 102 | +0.114 | +0.081 to +0.150 | 0.0000 |
| TSPulse (FT)* | +0.142 | +0.110 to +0.173 | 0.0000 | 226 / 77 | +0.147 | +0.114 to +0.179 | 0.0000 |

## Post-evaluation variant: single model (seed 0), channels with fewer than 32 distinct values left out: by dataset, against CHARM*

Contribution is the dataset's share of the difference of the two means (series count x difference / all series).

| Dataset | Series | Ours | Theirs | Difference | Contribution |
|---|---|---|---|---|---|
| UCR | 70 | 0.544 | 0.491 | +0.053 | +0.011 |
| SMD | 33 | 0.870 | 0.838 | +0.032 | +0.003 |
| Exathlon | 30 | 0.952 | 0.963 | -0.011 | -0.001 |
| YAHOO | 30 | 0.850 | 0.736 | +0.114 | +0.010 |
| OPPORTUNITY | 27 | 0.667 | 0.747 | -0.080 | -0.006 |
| NAB | 23 | 0.582 | 0.727 | -0.145 | -0.010 |
| WSD | 20 | 0.648 | 0.668 | -0.020 | -0.001 |
| SVDB | 18 | 0.643 | 0.692 | -0.049 | -0.003 |
| SMAP | 17 | 0.877 | 0.866 | +0.011 | +0.001 |
| IOPS | 15 | 0.670 | 0.457 | +0.214 | +0.009 |
| TODS | 13 | 0.885 | 0.728 | +0.157 | +0.006 |
| LTDB | 8 | 0.595 | 0.623 | -0.028 | -0.001 |
| MGAB | 8 | 0.014 | 0.222 | -0.208 | -0.005 |
| NEK | 8 | 0.839 | 0.659 | +0.180 | +0.004 |
| Stock | 8 | 0.698 | 0.705 | -0.007 | -0.000 |
| MITDB | 7 | 0.499 | 0.482 | +0.017 | +0.000 |
| MSL | 7 | 0.549 | 0.580 | -0.031 | -0.001 |
| SED | 2 | 0.927 | 0.989 | -0.062 | -0.000 |
| TAO | 2 | 0.887 | 0.886 | +0.001 | +0.000 |
| CATSv2 | 1 | 0.272 | 0.317 | -0.045 | -0.000 |
| Daphnet | 1 | 0.346 | 0.561 | -0.215 | -0.001 |
| Power | 1 | 0.696 | 0.275 | +0.421 | +0.001 |
| SWaT | 1 | 0.224 | 0.444 | -0.221 | -0.001 |

## Ours, one model distilled from the four (half teachers, half labels), frozen inference settings: paired differences

Difference in VUS-PR per series (ours minus theirs), 95% bootstrap interval over series, Wilcoxon signed-rank p-value; a win or loss is a difference beyond 0.01.

| Against | Difference | 95% CI | p | Wins / losses | Difference, distinct | 95% CI | p |
|---|---|---|---|---|---|---|---|
| CHARM* | +0.038 | +0.011 to +0.066 | 0.1237 | 148 / 137 | +0.040 | +0.013 to +0.068 | 0.0891 |
| Syntropic* | +0.046 | +0.018 to +0.072 | 0.0008 | 170 / 122 | +0.050 | +0.023 to +0.077 | 0.0004 |
| VERITY* | +0.109 | +0.076 to +0.141 | 0.0000 | 192 / 102 | +0.116 | +0.083 to +0.149 | 0.0000 |
| TimeRCD_MAFT* | +0.130 | +0.098 to +0.161 | 0.0000 | 198 / 104 | +0.137 | +0.106 to +0.172 | 0.0000 |
| TSPulse (FT)* | +0.164 | +0.130 to +0.197 | 0.0000 | 220 / 73 | +0.170 | +0.135 to +0.205 | 0.0000 |

## Ours, one model distilled from the four (half teachers, half labels), frozen inference settings: by dataset, against CHARM*

Contribution is the dataset's share of the difference of the two means (series count x difference / all series).

| Dataset | Series | Ours | Theirs | Difference | Contribution |
|---|---|---|---|---|---|
| UCR | 70 | 0.569 | 0.491 | +0.079 | +0.016 |
| SMD | 33 | 0.840 | 0.838 | +0.002 | +0.000 |
| Exathlon | 30 | 0.930 | 0.963 | -0.033 | -0.003 |
| YAHOO | 30 | 0.866 | 0.736 | +0.130 | +0.011 |
| OPPORTUNITY | 27 | 0.919 | 0.747 | +0.172 | +0.013 |
| NAB | 23 | 0.608 | 0.727 | -0.119 | -0.008 |
| WSD | 20 | 0.624 | 0.668 | -0.043 | -0.002 |
| SVDB | 18 | 0.646 | 0.692 | -0.046 | -0.002 |
| SMAP | 17 | 0.903 | 0.866 | +0.038 | +0.002 |
| IOPS | 15 | 0.628 | 0.457 | +0.171 | +0.007 |
| TODS | 13 | 0.855 | 0.728 | +0.127 | +0.005 |
| LTDB | 8 | 0.589 | 0.623 | -0.034 | -0.001 |
| MGAB | 8 | 0.012 | 0.222 | -0.210 | -0.005 |
| NEK | 8 | 0.853 | 0.659 | +0.193 | +0.004 |
| Stock | 8 | 0.728 | 0.705 | +0.023 | +0.001 |
| MITDB | 7 | 0.507 | 0.482 | +0.025 | +0.000 |
| MSL | 7 | 0.579 | 0.580 | -0.001 | -0.000 |
| SED | 2 | 0.899 | 0.989 | -0.090 | -0.001 |
| TAO | 2 | 0.912 | 0.886 | +0.026 | +0.000 |
| CATSv2 | 1 | 0.288 | 0.317 | -0.029 | -0.000 |
| Daphnet | 1 | 0.354 | 0.561 | -0.207 | -0.001 |
| Power | 1 | 0.484 | 0.275 | +0.210 | +0.001 |
| SWaT | 1 | 0.322 | 0.444 | -0.122 | -0.000 |

## Ours, one model distilled from the four (half teachers, half labels), student seed 4: paired differences

Difference in VUS-PR per series (ours minus theirs), 95% bootstrap interval over series, Wilcoxon signed-rank p-value; a win or loss is a difference beyond 0.01.

| Against | Difference | 95% CI | p | Wins / losses | Difference, distinct | 95% CI | p |
|---|---|---|---|---|---|---|---|
| CHARM* | +0.044 | +0.017 to +0.073 | 0.0175 | 158 / 131 | +0.047 | +0.020 to +0.076 | 0.0094 |
| Syntropic* | +0.053 | +0.026 to +0.078 | 0.0007 | 167 / 124 | +0.057 | +0.030 to +0.084 | 0.0002 |
| VERITY* | +0.116 | +0.083 to +0.148 | 0.0000 | 199 / 98 | +0.123 | +0.092 to +0.156 | 0.0000 |
| TimeRCD_MAFT* | +0.136 | +0.104 to +0.166 | 0.0000 | 195 / 102 | +0.145 | +0.114 to +0.179 | 0.0000 |
| TSPulse (FT)* | +0.170 | +0.136 to +0.204 | 0.0000 | 224 / 73 | +0.178 | +0.143 to +0.213 | 0.0000 |

## Ours, one model distilled from the four (half teachers, half labels), student seed 4: by dataset, against CHARM*

Contribution is the dataset's share of the difference of the two means (series count x difference / all series).

| Dataset | Series | Ours | Theirs | Difference | Contribution |
|---|---|---|---|---|---|
| UCR | 70 | 0.586 | 0.491 | +0.095 | +0.019 |
| SMD | 33 | 0.836 | 0.838 | -0.002 | -0.000 |
| Exathlon | 30 | 0.907 | 0.963 | -0.056 | -0.005 |
| YAHOO | 30 | 0.910 | 0.736 | +0.174 | +0.015 |
| OPPORTUNITY | 27 | 0.936 | 0.747 | +0.189 | +0.015 |
| NAB | 23 | 0.600 | 0.727 | -0.126 | -0.008 |
| WSD | 20 | 0.634 | 0.668 | -0.034 | -0.002 |
| SVDB | 18 | 0.659 | 0.692 | -0.033 | -0.002 |
| SMAP | 17 | 0.898 | 0.866 | +0.032 | +0.002 |
| IOPS | 15 | 0.635 | 0.457 | +0.178 | +0.008 |
| TODS | 13 | 0.866 | 0.728 | +0.138 | +0.005 |
| LTDB | 8 | 0.583 | 0.623 | -0.040 | -0.001 |
| MGAB | 8 | 0.013 | 0.222 | -0.209 | -0.005 |
| NEK | 8 | 0.852 | 0.659 | +0.193 | +0.004 |
| Stock | 8 | 0.715 | 0.705 | +0.010 | +0.000 |
| MITDB | 7 | 0.522 | 0.482 | +0.039 | +0.001 |
| MSL | 7 | 0.532 | 0.580 | -0.048 | -0.001 |
| SED | 2 | 0.821 | 0.989 | -0.168 | -0.001 |
| TAO | 2 | 0.931 | 0.886 | +0.046 | +0.000 |
| CATSv2 | 1 | 0.279 | 0.317 | -0.038 | -0.000 |
| Daphnet | 1 | 0.356 | 0.561 | -0.204 | -0.001 |
| Power | 1 | 0.637 | 0.275 | +0.362 | +0.001 |
| SWaT | 1 | 0.343 | 0.444 | -0.102 | -0.000 |

## Post-hoc variant: mean of four models, prefix and later data scored apart + alignment: paired differences

Difference in VUS-PR per series (ours minus theirs), 95% bootstrap interval over series, Wilcoxon signed-rank p-value; a win or loss is a difference beyond 0.01.

| Against | Difference | 95% CI | p | Wins / losses | Difference, distinct | 95% CI | p |
|---|---|---|---|---|---|---|---|
| CHARM* | +0.045 | +0.017 to +0.074 | 0.0107 | 166 / 131 | +0.047 | +0.020 to +0.075 | 0.0097 |
| Syntropic* | +0.053 | +0.025 to +0.079 | 0.0002 | 177 / 116 | +0.056 | +0.029 to +0.085 | 0.0001 |
| VERITY* | +0.116 | +0.085 to +0.148 | 0.0000 | 203 / 103 | +0.123 | +0.091 to +0.155 | 0.0000 |
| TimeRCD_MAFT* | +0.137 | +0.104 to +0.169 | 0.0000 | 207 / 92 | +0.144 | +0.113 to +0.180 | 0.0000 |
| TSPulse (FT)* | +0.171 | +0.136 to +0.204 | 0.0000 | 230 / 72 | +0.177 | +0.145 to +0.211 | 0.0000 |

## Post-hoc variant: mean of four models, prefix and later data scored apart + alignment: by dataset, against CHARM*

Contribution is the dataset's share of the difference of the two means (series count x difference / all series).

| Dataset | Series | Ours | Theirs | Difference | Contribution |
|---|---|---|---|---|---|
| UCR | 70 | 0.579 | 0.491 | +0.088 | +0.018 |
| SMD | 33 | 0.874 | 0.838 | +0.036 | +0.003 |
| Exathlon | 30 | 0.946 | 0.963 | -0.017 | -0.001 |
| YAHOO | 30 | 0.892 | 0.736 | +0.156 | +0.013 |
| OPPORTUNITY | 27 | 0.858 | 0.747 | +0.111 | +0.009 |
| NAB | 23 | 0.607 | 0.727 | -0.119 | -0.008 |
| WSD | 20 | 0.618 | 0.668 | -0.050 | -0.003 |
| SVDB | 18 | 0.650 | 0.692 | -0.043 | -0.002 |
| SMAP | 17 | 0.890 | 0.866 | +0.024 | +0.001 |
| IOPS | 15 | 0.679 | 0.457 | +0.223 | +0.010 |
| TODS | 13 | 0.879 | 0.728 | +0.151 | +0.006 |
| LTDB | 8 | 0.602 | 0.623 | -0.021 | -0.000 |
| MGAB | 8 | 0.012 | 0.222 | -0.210 | -0.005 |
| NEK | 8 | 0.826 | 0.659 | +0.167 | +0.004 |
| Stock | 8 | 0.696 | 0.705 | -0.008 | -0.000 |
| MITDB | 7 | 0.546 | 0.482 | +0.064 | +0.001 |
| MSL | 7 | 0.611 | 0.580 | +0.031 | +0.001 |
| SED | 2 | 0.905 | 0.989 | -0.084 | -0.000 |
| TAO | 2 | 0.903 | 0.886 | +0.017 | +0.000 |
| CATSv2 | 1 | 0.277 | 0.317 | -0.040 | -0.000 |
| Daphnet | 1 | 0.353 | 0.561 | -0.207 | -0.001 |
| Power | 1 | 0.634 | 0.275 | +0.360 | +0.001 |
| SWaT | 1 | 0.263 | 0.444 | -0.182 | -0.001 |

## Post-hoc variant: single model, prefix and later data scored apart + alignment: paired differences

Difference in VUS-PR per series (ours minus theirs), 95% bootstrap interval over series, Wilcoxon signed-rank p-value; a win or loss is a difference beyond 0.01.

| Against | Difference | 95% CI | p | Wins / losses | Difference, distinct | 95% CI | p |
|---|---|---|---|---|---|---|---|
| CHARM* | +0.019 | -0.010 to +0.049 | 0.3766 | 150 / 146 | +0.019 | -0.007 to +0.049 | 0.3980 |
| Syntropic* | +0.028 | -0.002 to +0.057 | 0.0301 | 168 / 133 | +0.029 | -0.000 to +0.059 | 0.0264 |
| VERITY* | +0.091 | +0.058 to +0.123 | 0.0000 | 194 / 106 | +0.096 | +0.063 to +0.129 | 0.0000 |
| TimeRCD_MAFT* | +0.111 | +0.077 to +0.145 | 0.0000 | 203 / 104 | +0.117 | +0.084 to +0.154 | 0.0000 |
| TSPulse (FT)* | +0.145 | +0.113 to +0.177 | 0.0000 | 225 / 78 | +0.150 | +0.118 to +0.182 | 0.0000 |

## Post-hoc variant: single model, prefix and later data scored apart + alignment: by dataset, against CHARM*

Contribution is the dataset's share of the difference of the two means (series count x difference / all series).

| Dataset | Series | Ours | Theirs | Difference | Contribution |
|---|---|---|---|---|---|
| UCR | 70 | 0.566 | 0.491 | +0.075 | +0.015 |
| SMD | 33 | 0.878 | 0.838 | +0.040 | +0.004 |
| Exathlon | 30 | 0.952 | 0.963 | -0.011 | -0.001 |
| YAHOO | 30 | 0.850 | 0.736 | +0.114 | +0.010 |
| OPPORTUNITY | 27 | 0.653 | 0.747 | -0.094 | -0.007 |
| NAB | 23 | 0.581 | 0.727 | -0.145 | -0.010 |
| WSD | 20 | 0.629 | 0.668 | -0.038 | -0.002 |
| SVDB | 18 | 0.640 | 0.692 | -0.052 | -0.003 |
| SMAP | 17 | 0.870 | 0.866 | +0.004 | +0.000 |
| IOPS | 15 | 0.672 | 0.457 | +0.216 | +0.009 |
| TODS | 13 | 0.887 | 0.728 | +0.159 | +0.006 |
| LTDB | 8 | 0.595 | 0.623 | -0.028 | -0.001 |
| MGAB | 8 | 0.014 | 0.222 | -0.208 | -0.005 |
| NEK | 8 | 0.839 | 0.659 | +0.180 | +0.004 |
| Stock | 8 | 0.698 | 0.705 | -0.007 | -0.000 |
| MITDB | 7 | 0.515 | 0.482 | +0.032 | +0.001 |
| MSL | 7 | 0.552 | 0.580 | -0.028 | -0.001 |
| SED | 2 | 0.961 | 0.989 | -0.028 | -0.000 |
| TAO | 2 | 0.887 | 0.886 | +0.001 | +0.000 |
| CATSv2 | 1 | 0.287 | 0.317 | -0.030 | -0.000 |
| Daphnet | 1 | 0.349 | 0.561 | -0.212 | -0.001 |
| Power | 1 | 0.613 | 0.275 | +0.338 | +0.001 |
| SWaT | 1 | 0.202 | 0.444 | -0.243 | -0.001 |
