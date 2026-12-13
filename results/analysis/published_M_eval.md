<!-- Rendered from published_M_eval.json; regenerate, do not edit. -->

# TSB-AD-M evaluation split: ours against the published per-series results

Mean VUS-PR over the 180 evaluation series and over the 161 distinct ones (series whose values equal a tuning series or an earlier evaluation series removed). Published numbers are the authors' own; * marks a leaderboard entry. The 16 best methods are shown.

| Method | All series | 95% CI | Distinct series | n | Average rank |
|---|---|---|---|---|---|
| Post-evaluation variant: mean of four models, channels with fewer than 32 distinct values left out | 0.620 | 0.571–0.668 | 0.578 | 180 | 4.42 |
| Post-evaluation variant: one model distilled from the four, channels with fewer than 32 distinct values left out | 0.619 | 0.571–0.668 | 0.580 | 180 | 4.54 |
| Post-evaluation variant: one model distilled from the four (student seed 4), channels with fewer than 32 distinct values left out | 0.612 | 0.562–0.661 | 0.572 | 180 | 4.57 |
| Ours, one model distilled from the four (half teachers, half labels), student seed 4 | 0.602 | 0.551–0.653 | 0.560 | 180 | 4.54 |
| Ours, one model distilled from the four (half teachers, half labels), frozen inference settings | 0.602 | 0.550–0.653 | 0.560 | 180 | 4.60 |
| Post-hoc variant: mean of four models, prefix and later data scored apart + alignment | 0.602 | 0.551–0.653 | 0.558 | 180 | 4.72 |
| Post-evaluation variant: single model (seed 0), channels with fewer than 32 distinct values left out | 0.599 | 0.551–0.646 | 0.554 | 180 | 4.59 |
| Ours, mean of four models, frozen inference + prefix calibration + RMS over channels | 0.598 | 0.546–0.650 | 0.554 | 180 | 4.69 |
| Post-hoc variant: single model, prefix and later data scored apart + alignment | 0.586 | 0.535–0.636 | 0.540 | 180 | 4.89 |
| Ours, single model (seed 0), frozen inference + prefix calibration + RMS over channels | 0.582 | 0.531–0.633 | 0.536 | 180 | 4.82 |
| CHARM* | 0.539 |  | 0.499 | 180 | 7.45 |
| AxonAD* | 0.495 |  | 0.439 | 180 | 6.53 |
| StreamVAE* | 0.435 |  | 0.384 | 180 | 9.91 |
| xLSTMAD* | 0.392 |  | 0.330 | 180 | 10.60 |
| TSPulse (FT)* | 0.387 |  | 0.321 | 180 | 13.82 |
| TSPulse (ZS)* | 0.361 |  | 0.292 | 180 | 14.85 |

Average rank over series (1 = best): published methods are ranked among themselves; each entry of ours is ranked among the published methods plus itself, where the best published rank is 7.14 (AxonAD*) next to Ours, mean of four models, frozen inference + prefix calibration + RMS over channels; 7.10 (AxonAD*) next to Ours, single model (seed 0), frozen inference + prefix calibration + RMS over channels; 7.17 (AxonAD*) next to Post-evaluation variant: mean of four models, channels with fewer than 32 distinct values left out; 7.12 (AxonAD*) next to Post-evaluation variant: single model (seed 0), channels with fewer than 32 distinct values left out; 7.13 (AxonAD*) next to Ours, one model distilled from the four (half teachers, half labels), frozen inference settings; 7.13 (AxonAD*) next to Ours, one model distilled from the four (half teachers, half labels), student seed 4; 7.15 (AxonAD*) next to Post-evaluation variant: one model distilled from the four, channels with fewer than 32 distinct values left out; 7.13 (AxonAD*) next to Post-evaluation variant: one model distilled from the four (student seed 4), channels with fewer than 32 distinct values left out; 7.15 (AxonAD*) next to Post-hoc variant: mean of four models, prefix and later data scored apart + alignment; 7.11 (AxonAD*) next to Post-hoc variant: single model, prefix and later data scored apart + alignment.

## Ours, mean of four models, frozen inference + prefix calibration + RMS over channels: paired differences

Difference in VUS-PR per series (ours minus theirs), 95% bootstrap interval over series, Wilcoxon signed-rank p-value; a win or loss is a difference beyond 0.01.

| Against | Difference | 95% CI | p | Wins / losses | Difference, distinct | 95% CI | p |
|---|---|---|---|---|---|---|---|
| CHARM* | +0.058 | +0.012 to +0.105 | 0.0334 | 90 / 79 | +0.055 | +0.004 to +0.109 | 0.0654 |
| AxonAD* | +0.102 | +0.053 to +0.156 | 0.0001 | 104 / 58 | +0.115 | +0.062 to +0.172 | 0.0001 |
| StreamVAE* | +0.162 | +0.116 to +0.212 | 0.0000 | 116 / 37 | +0.170 | +0.120 to +0.219 | 0.0000 |
| xLSTMAD* | +0.206 | +0.167 to +0.247 | 0.0000 | 152 / 24 | +0.223 | +0.182 to +0.265 | 0.0000 |
| TSPulse (FT)* | +0.211 | +0.169 to +0.259 | 0.0000 | 142 / 28 | +0.233 | +0.186 to +0.282 | 0.0000 |

## Ours, mean of four models, frozen inference + prefix calibration + RMS over channels: by dataset, against CHARM*

Contribution is the dataset's share of the difference of the two means (series count x difference / all series).

| Dataset | Series | Ours | Theirs | Difference | Contribution |
|---|---|---|---|---|---|
| SVDB | 28 | 0.541 | 0.613 | -0.072 | -0.011 |
| Exathlon | 25 | 0.994 | 0.931 | +0.063 | +0.009 |
| SMAP | 25 | 0.731 | 0.722 | +0.009 | +0.001 |
| GHL | 23 | 0.073 | 0.304 | -0.232 | -0.030 |
| SMD | 20 | 0.490 | 0.285 | +0.205 | +0.023 |
| MSL | 14 | 0.761 | 0.537 | +0.223 | +0.017 |
| MITDB | 11 | 0.386 | 0.457 | -0.071 | -0.004 |
| TAO | 11 | 0.930 | 0.710 | +0.220 | +0.013 |
| OPPORTUNITY | 7 | 0.568 | 0.086 | +0.482 | +0.019 |
| CATSv2 | 5 | 0.663 | 0.119 | +0.544 | +0.015 |
| LTDB | 4 | 0.516 | 0.440 | +0.076 | +0.002 |
| SWaT | 2 | 0.569 | 0.454 | +0.115 | +0.001 |
| CreditCard | 1 | 0.108 | 0.056 | +0.052 | +0.000 |
| Daphnet | 1 | 0.340 | 0.388 | -0.048 | -0.000 |
| GECCO | 1 | 0.462 | 0.068 | +0.394 | +0.002 |
| Genesis | 1 | 0.963 | 0.930 | +0.033 | +0.000 |
| PSM | 1 | 0.347 | 0.226 | +0.120 | +0.001 |

## Ours, single model (seed 0), frozen inference + prefix calibration + RMS over channels: paired differences

Difference in VUS-PR per series (ours minus theirs), 95% bootstrap interval over series, Wilcoxon signed-rank p-value; a win or loss is a difference beyond 0.01.

| Against | Difference | 95% CI | p | Wins / losses | Difference, distinct | 95% CI | p |
|---|---|---|---|---|---|---|---|
| CHARM* | +0.043 | -0.003 to +0.090 | 0.0927 | 90 / 78 | +0.038 | -0.012 to +0.090 | 0.1821 |
| AxonAD* | +0.087 | +0.040 to +0.138 | 0.0007 | 99 / 60 | +0.097 | +0.044 to +0.152 | 0.0005 |
| StreamVAE* | +0.147 | +0.103 to +0.194 | 0.0000 | 115 / 38 | +0.153 | +0.103 to +0.200 | 0.0000 |
| xLSTMAD* | +0.190 | +0.153 to +0.230 | 0.0000 | 146 / 24 | +0.206 | +0.166 to +0.247 | 0.0000 |
| TSPulse (FT)* | +0.196 | +0.154 to +0.241 | 0.0000 | 142 / 27 | +0.215 | +0.169 to +0.264 | 0.0000 |

## Ours, single model (seed 0), frozen inference + prefix calibration + RMS over channels: by dataset, against CHARM*

Contribution is the dataset's share of the difference of the two means (series count x difference / all series).

| Dataset | Series | Ours | Theirs | Difference | Contribution |
|---|---|---|---|---|---|
| SVDB | 28 | 0.535 | 0.613 | -0.078 | -0.012 |
| Exathlon | 25 | 0.993 | 0.931 | +0.063 | +0.009 |
| SMAP | 25 | 0.716 | 0.722 | -0.007 | -0.001 |
| GHL | 23 | 0.057 | 0.304 | -0.247 | -0.032 |
| SMD | 20 | 0.487 | 0.285 | +0.202 | +0.022 |
| MSL | 14 | 0.718 | 0.537 | +0.180 | +0.014 |
| MITDB | 11 | 0.378 | 0.457 | -0.080 | -0.005 |
| TAO | 11 | 0.908 | 0.710 | +0.198 | +0.012 |
| OPPORTUNITY | 7 | 0.462 | 0.086 | +0.377 | +0.015 |
| CATSv2 | 5 | 0.657 | 0.119 | +0.538 | +0.015 |
| LTDB | 4 | 0.508 | 0.440 | +0.068 | +0.002 |
| SWaT | 2 | 0.537 | 0.454 | +0.083 | +0.001 |
| CreditCard | 1 | 0.097 | 0.056 | +0.041 | +0.000 |
| Daphnet | 1 | 0.355 | 0.388 | -0.032 | -0.000 |
| GECCO | 1 | 0.487 | 0.068 | +0.419 | +0.002 |
| Genesis | 1 | 0.958 | 0.930 | +0.027 | +0.000 |
| PSM | 1 | 0.364 | 0.226 | +0.138 | +0.001 |

## Post-evaluation variant: mean of four models, channels with fewer than 32 distinct values left out: paired differences

Difference in VUS-PR per series (ours minus theirs), 95% bootstrap interval over series, Wilcoxon signed-rank p-value; a win or loss is a difference beyond 0.01.

| Against | Difference | 95% CI | p | Wins / losses | Difference, distinct | 95% CI | p |
|---|---|---|---|---|---|---|---|
| CHARM* | +0.080 | +0.037 to +0.127 | 0.0006 | 98 / 70 | +0.080 | +0.030 to +0.131 | 0.0017 |
| AxonAD* | +0.124 | +0.078 to +0.174 | 0.0000 | 107 / 54 | +0.139 | +0.088 to +0.191 | 0.0000 |
| StreamVAE* | +0.184 | +0.138 to +0.234 | 0.0000 | 122 / 38 | +0.195 | +0.145 to +0.244 | 0.0000 |
| xLSTMAD* | +0.227 | +0.189 to +0.269 | 0.0000 | 156 / 23 | +0.248 | +0.206 to +0.290 | 0.0000 |
| TSPulse (FT)* | +0.233 | +0.190 to +0.283 | 0.0000 | 146 / 28 | +0.257 | +0.210 to +0.307 | 0.0000 |

## Post-evaluation variant: mean of four models, channels with fewer than 32 distinct values left out: by dataset, against CHARM*

Contribution is the dataset's share of the difference of the two means (series count x difference / all series).

| Dataset | Series | Ours | Theirs | Difference | Contribution |
|---|---|---|---|---|---|
| SVDB | 28 | 0.541 | 0.613 | -0.072 | -0.011 |
| Exathlon | 25 | 0.994 | 0.931 | +0.063 | +0.009 |
| SMAP | 25 | 0.731 | 0.722 | +0.009 | +0.001 |
| GHL | 23 | 0.255 | 0.304 | -0.050 | -0.006 |
| SMD | 20 | 0.470 | 0.285 | +0.185 | +0.021 |
| MSL | 14 | 0.761 | 0.537 | +0.223 | +0.017 |
| MITDB | 11 | 0.386 | 0.457 | -0.071 | -0.004 |
| TAO | 11 | 0.930 | 0.710 | +0.220 | +0.013 |
| OPPORTUNITY | 7 | 0.589 | 0.086 | +0.503 | +0.020 |
| CATSv2 | 5 | 0.670 | 0.119 | +0.551 | +0.015 |
| LTDB | 4 | 0.516 | 0.440 | +0.076 | +0.002 |
| SWaT | 2 | 0.565 | 0.454 | +0.112 | +0.001 |
| CreditCard | 1 | 0.108 | 0.056 | +0.052 | +0.000 |
| Daphnet | 1 | 0.340 | 0.388 | -0.048 | -0.000 |
| GECCO | 1 | 0.462 | 0.068 | +0.394 | +0.002 |
| Genesis | 1 | 0.961 | 0.930 | +0.031 | +0.000 |
| PSM | 1 | 0.347 | 0.226 | +0.120 | +0.001 |

## Post-evaluation variant: single model (seed 0), channels with fewer than 32 distinct values left out: paired differences

Difference in VUS-PR per series (ours minus theirs), 95% bootstrap interval over series, Wilcoxon signed-rank p-value; a win or loss is a difference beyond 0.01.

| Against | Difference | 95% CI | p | Wins / losses | Difference, distinct | 95% CI | p |
|---|---|---|---|---|---|---|---|
| CHARM* | +0.059 | +0.015 to +0.104 | 0.0091 | 95 / 73 | +0.055 | +0.006 to +0.106 | 0.0253 |
| AxonAD* | +0.103 | +0.056 to +0.152 | 0.0001 | 100 / 59 | +0.115 | +0.065 to +0.166 | 0.0000 |
| StreamVAE* | +0.163 | +0.119 to +0.210 | 0.0000 | 121 / 39 | +0.170 | +0.121 to +0.218 | 0.0000 |
| xLSTMAD* | +0.206 | +0.169 to +0.246 | 0.0000 | 151 / 22 | +0.224 | +0.183 to +0.265 | 0.0000 |
| TSPulse (FT)* | +0.212 | +0.170 to +0.257 | 0.0000 | 146 / 27 | +0.233 | +0.187 to +0.282 | 0.0000 |

## Post-evaluation variant: single model (seed 0), channels with fewer than 32 distinct values left out: by dataset, against CHARM*

Contribution is the dataset's share of the difference of the two means (series count x difference / all series).

| Dataset | Series | Ours | Theirs | Difference | Contribution |
|---|---|---|---|---|---|
| SVDB | 28 | 0.535 | 0.613 | -0.078 | -0.012 |
| Exathlon | 25 | 0.995 | 0.931 | +0.064 | +0.009 |
| SMAP | 25 | 0.716 | 0.722 | -0.007 | -0.001 |
| GHL | 23 | 0.195 | 0.304 | -0.110 | -0.014 |
| SMD | 20 | 0.466 | 0.285 | +0.181 | +0.020 |
| MSL | 14 | 0.718 | 0.537 | +0.180 | +0.014 |
| MITDB | 11 | 0.378 | 0.457 | -0.080 | -0.005 |
| TAO | 11 | 0.908 | 0.710 | +0.198 | +0.012 |
| OPPORTUNITY | 7 | 0.469 | 0.086 | +0.383 | +0.015 |
| CATSv2 | 5 | 0.665 | 0.119 | +0.547 | +0.015 |
| LTDB | 4 | 0.508 | 0.440 | +0.068 | +0.002 |
| SWaT | 2 | 0.546 | 0.454 | +0.093 | +0.001 |
| CreditCard | 1 | 0.097 | 0.056 | +0.041 | +0.000 |
| Daphnet | 1 | 0.355 | 0.388 | -0.032 | -0.000 |
| GECCO | 1 | 0.487 | 0.068 | +0.419 | +0.002 |
| Genesis | 1 | 0.965 | 0.930 | +0.035 | +0.000 |
| PSM | 1 | 0.364 | 0.226 | +0.138 | +0.001 |

## Ours, one model distilled from the four (half teachers, half labels), frozen inference settings: paired differences

Difference in VUS-PR per series (ours minus theirs), 95% bootstrap interval over series, Wilcoxon signed-rank p-value; a win or loss is a difference beyond 0.01.

| Against | Difference | 95% CI | p | Wins / losses | Difference, distinct | 95% CI | p |
|---|---|---|---|---|---|---|---|
| CHARM* | +0.062 | +0.015 to +0.111 | 0.0335 | 90 / 77 | +0.061 | +0.008 to +0.116 | 0.0724 |
| AxonAD* | +0.106 | +0.057 to +0.159 | 0.0001 | 106 / 58 | +0.121 | +0.067 to +0.178 | 0.0001 |
| StreamVAE* | +0.166 | +0.119 to +0.216 | 0.0000 | 120 / 38 | +0.176 | +0.124 to +0.228 | 0.0000 |
| xLSTMAD* | +0.210 | +0.168 to +0.251 | 0.0000 | 154 / 22 | +0.229 | +0.187 to +0.271 | 0.0000 |
| TSPulse (FT)* | +0.215 | +0.171 to +0.264 | 0.0000 | 140 / 31 | +0.239 | +0.190 to +0.290 | 0.0000 |

## Ours, one model distilled from the four (half teachers, half labels), frozen inference settings: by dataset, against CHARM*

Contribution is the dataset's share of the difference of the two means (series count x difference / all series).

| Dataset | Series | Ours | Theirs | Difference | Contribution |
|---|---|---|---|---|---|
| SVDB | 28 | 0.519 | 0.613 | -0.095 | -0.015 |
| Exathlon | 25 | 0.993 | 0.931 | +0.062 | +0.009 |
| SMAP | 25 | 0.742 | 0.722 | +0.020 | +0.003 |
| GHL | 23 | 0.098 | 0.304 | -0.206 | -0.026 |
| SMD | 20 | 0.483 | 0.285 | +0.197 | +0.022 |
| MSL | 14 | 0.710 | 0.537 | +0.172 | +0.013 |
| MITDB | 11 | 0.405 | 0.457 | -0.052 | -0.003 |
| TAO | 11 | 0.952 | 0.710 | +0.242 | +0.015 |
| OPPORTUNITY | 7 | 0.705 | 0.086 | +0.620 | +0.024 |
| CATSv2 | 5 | 0.686 | 0.119 | +0.568 | +0.016 |
| LTDB | 4 | 0.503 | 0.440 | +0.063 | +0.001 |
| SWaT | 2 | 0.561 | 0.454 | +0.107 | +0.001 |
| CreditCard | 1 | 0.115 | 0.056 | +0.059 | +0.000 |
| Daphnet | 1 | 0.326 | 0.388 | -0.062 | -0.000 |
| GECCO | 1 | 0.398 | 0.068 | +0.330 | +0.002 |
| Genesis | 1 | 0.966 | 0.930 | +0.036 | +0.000 |
| PSM | 1 | 0.327 | 0.226 | +0.101 | +0.001 |

## Ours, one model distilled from the four (half teachers, half labels), student seed 4: paired differences

Difference in VUS-PR per series (ours minus theirs), 95% bootstrap interval over series, Wilcoxon signed-rank p-value; a win or loss is a difference beyond 0.01.

| Against | Difference | 95% CI | p | Wins / losses | Difference, distinct | 95% CI | p |
|---|---|---|---|---|---|---|---|
| CHARM* | +0.063 | +0.016 to +0.112 | 0.0240 | 92 / 74 | +0.062 | +0.009 to +0.118 | 0.0467 |
| AxonAD* | +0.107 | +0.058 to +0.158 | 0.0001 | 104 / 57 | +0.121 | +0.067 to +0.178 | 0.0000 |
| StreamVAE* | +0.167 | +0.120 to +0.217 | 0.0000 | 119 / 37 | +0.177 | +0.124 to +0.229 | 0.0000 |
| xLSTMAD* | +0.210 | +0.170 to +0.251 | 0.0000 | 152 / 21 | +0.230 | +0.189 to +0.273 | 0.0000 |
| TSPulse (FT)* | +0.216 | +0.171 to +0.264 | 0.0000 | 142 / 30 | +0.239 | +0.190 to +0.290 | 0.0000 |

## Ours, one model distilled from the four (half teachers, half labels), student seed 4: by dataset, against CHARM*

Contribution is the dataset's share of the difference of the two means (series count x difference / all series).

| Dataset | Series | Ours | Theirs | Difference | Contribution |
|---|---|---|---|---|---|
| SVDB | 28 | 0.541 | 0.613 | -0.072 | -0.011 |
| Exathlon | 25 | 0.992 | 0.931 | +0.061 | +0.008 |
| SMAP | 25 | 0.708 | 0.722 | -0.014 | -0.002 |
| GHL | 23 | 0.096 | 0.304 | -0.209 | -0.027 |
| SMD | 20 | 0.495 | 0.285 | +0.210 | +0.023 |
| MSL | 14 | 0.697 | 0.537 | +0.159 | +0.012 |
| MITDB | 11 | 0.400 | 0.457 | -0.057 | -0.004 |
| TAO | 11 | 0.956 | 0.710 | +0.245 | +0.015 |
| OPPORTUNITY | 7 | 0.744 | 0.086 | +0.658 | +0.026 |
| CATSv2 | 5 | 0.674 | 0.119 | +0.555 | +0.015 |
| LTDB | 4 | 0.501 | 0.440 | +0.061 | +0.001 |
| SWaT | 2 | 0.568 | 0.454 | +0.114 | +0.001 |
| CreditCard | 1 | 0.106 | 0.056 | +0.050 | +0.000 |
| Daphnet | 1 | 0.406 | 0.388 | +0.018 | +0.000 |
| GECCO | 1 | 0.377 | 0.068 | +0.309 | +0.002 |
| Genesis | 1 | 0.983 | 0.930 | +0.053 | +0.000 |
| PSM | 1 | 0.374 | 0.226 | +0.148 | +0.001 |

## Post-evaluation variant: one model distilled from the four, channels with fewer than 32 distinct values left out: paired differences

Difference in VUS-PR per series (ours minus theirs), 95% bootstrap interval over series, Wilcoxon signed-rank p-value; a win or loss is a difference beyond 0.01.

| Against | Difference | 95% CI | p | Wins / losses | Difference, distinct | 95% CI | p |
|---|---|---|---|---|---|---|---|
| CHARM* | +0.080 | +0.035 to +0.127 | 0.0009 | 98 / 68 | +0.081 | +0.031 to +0.132 | 0.0023 |
| AxonAD* | +0.124 | +0.077 to +0.172 | 0.0000 | 110 / 54 | +0.141 | +0.088 to +0.194 | 0.0000 |
| StreamVAE* | +0.184 | +0.134 to +0.233 | 0.0000 | 121 / 38 | +0.196 | +0.144 to +0.247 | 0.0000 |
| xLSTMAD* | +0.227 | +0.187 to +0.269 | 0.0000 | 151 / 21 | +0.249 | +0.205 to +0.292 | 0.0000 |
| TSPulse (FT)* | +0.233 | +0.188 to +0.283 | 0.0000 | 142 / 32 | +0.259 | +0.209 to +0.310 | 0.0000 |

## Post-evaluation variant: one model distilled from the four, channels with fewer than 32 distinct values left out: by dataset, against CHARM*

Contribution is the dataset's share of the difference of the two means (series count x difference / all series).

| Dataset | Series | Ours | Theirs | Difference | Contribution |
|---|---|---|---|---|---|
| SVDB | 28 | 0.519 | 0.613 | -0.095 | -0.015 |
| Exathlon | 25 | 0.989 | 0.931 | +0.058 | +0.008 |
| SMAP | 25 | 0.742 | 0.722 | +0.020 | +0.003 |
| GHL | 23 | 0.268 | 0.304 | -0.037 | -0.005 |
| SMD | 20 | 0.446 | 0.285 | +0.160 | +0.018 |
| MSL | 14 | 0.710 | 0.537 | +0.172 | +0.013 |
| MITDB | 11 | 0.405 | 0.457 | -0.052 | -0.003 |
| TAO | 11 | 0.952 | 0.710 | +0.242 | +0.015 |
| OPPORTUNITY | 7 | 0.712 | 0.086 | +0.627 | +0.024 |
| CATSv2 | 5 | 0.690 | 0.119 | +0.572 | +0.016 |
| LTDB | 4 | 0.503 | 0.440 | +0.063 | +0.001 |
| SWaT | 2 | 0.566 | 0.454 | +0.113 | +0.001 |
| CreditCard | 1 | 0.115 | 0.056 | +0.059 | +0.000 |
| Daphnet | 1 | 0.326 | 0.388 | -0.062 | -0.000 |
| GECCO | 1 | 0.398 | 0.068 | +0.330 | +0.002 |
| Genesis | 1 | 0.966 | 0.930 | +0.035 | +0.000 |
| PSM | 1 | 0.327 | 0.226 | +0.101 | +0.001 |

## Post-evaluation variant: one model distilled from the four (student seed 4), channels with fewer than 32 distinct values left out: paired differences

Difference in VUS-PR per series (ours minus theirs), 95% bootstrap interval over series, Wilcoxon signed-rank p-value; a win or loss is a difference beyond 0.01.

| Against | Difference | 95% CI | p | Wins / losses | Difference, distinct | 95% CI | p |
|---|---|---|---|---|---|---|---|
| CHARM* | +0.072 | +0.027 to +0.120 | 0.0032 | 97 / 69 | +0.073 | +0.021 to +0.127 | 0.0067 |
| AxonAD* | +0.116 | +0.069 to +0.165 | 0.0000 | 105 / 58 | +0.133 | +0.080 to +0.186 | 0.0000 |
| StreamVAE* | +0.176 | +0.128 to +0.226 | 0.0000 | 122 / 37 | +0.188 | +0.136 to +0.239 | 0.0000 |
| xLSTMAD* | +0.219 | +0.180 to +0.262 | 0.0000 | 153 / 20 | +0.241 | +0.196 to +0.285 | 0.0000 |
| TSPulse (FT)* | +0.225 | +0.180 to +0.275 | 0.0000 | 142 / 30 | +0.250 | +0.199 to +0.303 | 0.0000 |

## Post-evaluation variant: one model distilled from the four (student seed 4), channels with fewer than 32 distinct values left out: by dataset, against CHARM*

Contribution is the dataset's share of the difference of the two means (series count x difference / all series).

| Dataset | Series | Ours | Theirs | Difference | Contribution |
|---|---|---|---|---|---|
| SVDB | 28 | 0.541 | 0.613 | -0.072 | -0.011 |
| Exathlon | 25 | 0.987 | 0.931 | +0.057 | +0.008 |
| SMAP | 25 | 0.708 | 0.722 | -0.014 | -0.002 |
| GHL | 23 | 0.207 | 0.304 | -0.098 | -0.013 |
| SMD | 20 | 0.456 | 0.285 | +0.171 | +0.019 |
| MSL | 14 | 0.697 | 0.537 | +0.159 | +0.012 |
| MITDB | 11 | 0.400 | 0.457 | -0.057 | -0.004 |
| TAO | 11 | 0.956 | 0.710 | +0.245 | +0.015 |
| OPPORTUNITY | 7 | 0.752 | 0.086 | +0.666 | +0.026 |
| CATSv2 | 5 | 0.678 | 0.119 | +0.559 | +0.016 |
| LTDB | 4 | 0.501 | 0.440 | +0.061 | +0.001 |
| SWaT | 2 | 0.563 | 0.454 | +0.109 | +0.001 |
| CreditCard | 1 | 0.106 | 0.056 | +0.050 | +0.000 |
| Daphnet | 1 | 0.406 | 0.388 | +0.018 | +0.000 |
| GECCO | 1 | 0.377 | 0.068 | +0.309 | +0.002 |
| Genesis | 1 | 0.975 | 0.930 | +0.044 | +0.000 |
| PSM | 1 | 0.374 | 0.226 | +0.148 | +0.001 |

## Post-hoc variant: mean of four models, prefix and later data scored apart + alignment: paired differences

Difference in VUS-PR per series (ours minus theirs), 95% bootstrap interval over series, Wilcoxon signed-rank p-value; a win or loss is a difference beyond 0.01.

| Against | Difference | 95% CI | p | Wins / losses | Difference, distinct | 95% CI | p |
|---|---|---|---|---|---|---|---|
| CHARM* | +0.062 | +0.017 to +0.109 | 0.0218 | 90 / 78 | +0.060 | +0.010 to +0.112 | 0.0465 |
| AxonAD* | +0.106 | +0.057 to +0.157 | 0.0001 | 104 / 61 | +0.119 | +0.066 to +0.175 | 0.0001 |
| StreamVAE* | +0.166 | +0.119 to +0.215 | 0.0000 | 118 / 37 | +0.174 | +0.124 to +0.223 | 0.0000 |
| xLSTMAD* | +0.209 | +0.170 to +0.251 | 0.0000 | 155 / 23 | +0.228 | +0.187 to +0.269 | 0.0000 |
| TSPulse (FT)* | +0.215 | +0.173 to +0.262 | 0.0000 | 145 / 27 | +0.237 | +0.190 to +0.286 | 0.0000 |

## Post-hoc variant: mean of four models, prefix and later data scored apart + alignment: by dataset, against CHARM*

Contribution is the dataset's share of the difference of the two means (series count x difference / all series).

| Dataset | Series | Ours | Theirs | Difference | Contribution |
|---|---|---|---|---|---|
| SVDB | 28 | 0.544 | 0.613 | -0.070 | -0.011 |
| Exathlon | 25 | 0.994 | 0.931 | +0.064 | +0.009 |
| SMAP | 25 | 0.733 | 0.722 | +0.011 | +0.002 |
| GHL | 23 | 0.091 | 0.304 | -0.214 | -0.027 |
| SMD | 20 | 0.488 | 0.285 | +0.202 | +0.022 |
| MSL | 14 | 0.752 | 0.537 | +0.215 | +0.017 |
| MITDB | 11 | 0.402 | 0.457 | -0.056 | -0.003 |
| TAO | 11 | 0.930 | 0.710 | +0.220 | +0.013 |
| OPPORTUNITY | 7 | 0.582 | 0.086 | +0.496 | +0.019 |
| CATSv2 | 5 | 0.673 | 0.119 | +0.554 | +0.015 |
| LTDB | 4 | 0.514 | 0.440 | +0.074 | +0.002 |
| SWaT | 2 | 0.585 | 0.454 | +0.131 | +0.001 |
| CreditCard | 1 | 0.108 | 0.056 | +0.052 | +0.000 |
| Daphnet | 1 | 0.337 | 0.388 | -0.050 | -0.000 |
| GECCO | 1 | 0.476 | 0.068 | +0.408 | +0.002 |
| Genesis | 1 | 0.961 | 0.930 | +0.031 | +0.000 |
| PSM | 1 | 0.336 | 0.226 | +0.109 | +0.001 |

## Post-hoc variant: single model, prefix and later data scored apart + alignment: paired differences

Difference in VUS-PR per series (ours minus theirs), 95% bootstrap interval over series, Wilcoxon signed-rank p-value; a win or loss is a difference beyond 0.01.

| Against | Difference | 95% CI | p | Wins / losses | Difference, distinct | 95% CI | p |
|---|---|---|---|---|---|---|---|
| CHARM* | +0.047 | +0.001 to +0.094 | 0.0842 | 88 / 78 | +0.041 | -0.008 to +0.094 | 0.1540 |
| AxonAD* | +0.091 | +0.043 to +0.140 | 0.0004 | 100 / 62 | +0.101 | +0.049 to +0.155 | 0.0003 |
| StreamVAE* | +0.151 | +0.106 to +0.198 | 0.0000 | 118 / 40 | +0.156 | +0.107 to +0.204 | 0.0000 |
| xLSTMAD* | +0.194 | +0.157 to +0.233 | 0.0000 | 150 / 25 | +0.210 | +0.169 to +0.251 | 0.0000 |
| TSPulse (FT)* | +0.199 | +0.158 to +0.244 | 0.0000 | 148 / 26 | +0.219 | +0.172 to +0.268 | 0.0000 |

## Post-hoc variant: single model, prefix and later data scored apart + alignment: by dataset, against CHARM*

Contribution is the dataset's share of the difference of the two means (series count x difference / all series).

| Dataset | Series | Ours | Theirs | Difference | Contribution |
|---|---|---|---|---|---|
| SVDB | 28 | 0.536 | 0.613 | -0.077 | -0.012 |
| Exathlon | 25 | 0.994 | 0.931 | +0.063 | +0.009 |
| SMAP | 25 | 0.717 | 0.722 | -0.006 | -0.001 |
| GHL | 23 | 0.075 | 0.304 | -0.229 | -0.029 |
| SMD | 20 | 0.482 | 0.285 | +0.196 | +0.022 |
| MSL | 14 | 0.719 | 0.537 | +0.181 | +0.014 |
| MITDB | 11 | 0.388 | 0.457 | -0.069 | -0.004 |
| TAO | 11 | 0.908 | 0.710 | +0.198 | +0.012 |
| OPPORTUNITY | 7 | 0.467 | 0.086 | +0.382 | +0.015 |
| CATSv2 | 5 | 0.670 | 0.119 | +0.551 | +0.015 |
| LTDB | 4 | 0.510 | 0.440 | +0.070 | +0.002 |
| SWaT | 2 | 0.543 | 0.454 | +0.089 | +0.001 |
| CreditCard | 1 | 0.097 | 0.056 | +0.041 | +0.000 |
| Daphnet | 1 | 0.352 | 0.388 | -0.035 | -0.000 |
| GECCO | 1 | 0.487 | 0.068 | +0.419 | +0.002 |
| Genesis | 1 | 0.958 | 0.930 | +0.027 | +0.000 |
| PSM | 1 | 0.358 | 0.226 | +0.131 | +0.001 |
