<!-- Rendered from hai.json; regenerate, do not edit. -->

# Development track HM: HAI testbed recordings

Mean VUS-PR. Development data, made after every benchmark had been seen: not a held-out result. Series of one group are not independent, so the intervals are too narrow. Differences are to Ours, single model (seed 0), frozen inference + prefix calibration + RMS over channels; wins and losses beyond 0.01.

## Split dev: 13 series, metric on the whole series

| Entry | Mean over series | Mean over versions | 2007 (2) | 2103 (5) | 2204 (4) | 2305 (2) | Difference | 95% CI | p | Wins / losses |
|---|---|---|---|---|---|---|---|---|---|---|
| Single model, prefix and later data scored apart + alignment + cross-channel views | 0.698 | 0.701 | 0.895 | 0.841 | 0.471 | 0.598 | +0.157 | +0.099 to +0.215 | 0.0002 | 12 / 0 |
| Single model, prefix and later data scored apart + cross-channel views | 0.696 | 0.700 | 0.895 | 0.841 | 0.465 | 0.598 | +0.155 | +0.098 to +0.212 | 0.0002 | 12 / 0 |
| Post-hoc variant: mean of four models, prefix and later data scored apart + alignment | 0.682 | 0.671 | 0.785 | 0.864 | 0.456 | 0.576 | +0.141 | +0.084 to +0.205 | 0.0002 | 12 / 0 |
| Post-hoc variant: single model, prefix and later data scored apart + alignment | 0.676 | 0.667 | 0.775 | 0.857 | 0.442 | 0.591 | +0.135 | +0.079 to +0.197 | 0.0002 | 12 / 0 |
| Single model, prefix and later data scored apart | 0.670 | 0.662 | 0.775 | 0.857 | 0.424 | 0.591 | +0.129 | +0.075 to +0.189 | 0.0002 | 12 / 0 |
| Single model, no query window across the prefix boundary | 0.666 | 0.657 | 0.775 | 0.858 | 0.415 | 0.578 | +0.125 | +0.074 to +0.185 | 0.0002 | 12 / 0 |
| P17b + alignment, no query window across the prefix boundary | 0.628 | 0.613 | 0.736 | 0.831 | 0.379 | 0.508 | +0.086 | +0.037 to +0.147 | 0.0081 | 10 / 2 |
| Single model + cross-channel residual views (ridge 0.1) | 0.587 | 0.596 | 0.814 | 0.728 | 0.340 | 0.501 | +0.046 | +0.024 to +0.068 | 0.0024 | 11 / 2 |
| Post-hoc variant: single model (seed 0) + operating-point alignment | 0.559 | 0.561 | 0.732 | 0.697 | 0.344 | 0.470 | +0.018 | +0.005 to +0.034 | 0.0078 | 5 / 0 |
| Ours, single model (seed 0), frozen inference + prefix calibration + RMS over channels | 0.541 | 0.542 | 0.695 | 0.688 | 0.317 | 0.468 | | | | |
| Ours, mean of four models, frozen inference + prefix calibration + RMS over channels | 0.533 | 0.535 | 0.694 | 0.672 | 0.319 | 0.456 | -0.008 | -0.020 to +0.001 | 0.3054 | 1 / 4 |
| P17c: self-scaled query view only, frozen inference | 0.524 | 0.531 | 0.709 | 0.652 | 0.307 | 0.456 | -0.017 | -0.044 to +0.001 | 0.1465 | 1 / 5 |
| P17b: gaps in the prior + self-scaled query view, frozen inference | 0.480 | 0.488 | 0.679 | 0.601 | 0.262 | 0.411 | -0.062 | -0.091 to -0.037 | 0.0012 | 0 / 11 |
| AxonAD (trained per series on the prefix, TSB-AD hyperparameters) | 0.462 | 0.434 | 0.498 | 0.677 | 0.253 | 0.309 | -0.079 | -0.150 to -0.016 | 0.0479 | 4 / 9 |
| Moving variance (96) | 0.459 | 0.443 | 0.716 | 0.692 | 0.175 | 0.188 | -0.082 | -0.175 to +0.004 | 0.1677 | 5 / 8 |
| PCA | 0.367 | 0.361 | 0.678 | 0.563 | 0.096 | 0.109 | -0.174 | -0.276 to -0.072 | 0.0105 | 2 / 9 |
| Squared difference | 0.084 | 0.083 | 0.088 | 0.112 | 0.047 | 0.087 | -0.457 | -0.566 to -0.343 | 0.0002 | 0 / 13 |
| Constant score | 0.035 | 0.038 | 0.042 | 0.024 | 0.037 | 0.050 | -0.507 | -0.626 to -0.383 | 0.0002 | 0 / 13 |

## Split chunks_4096: 44 series, metric on the points after the prefix

| Entry | Mean over series | Mean over versions | 2007 (8) | 2103 (14) | 2204 (15) | 2305 (7) | Difference | 95% CI | p | Wins / losses |
|---|---|---|---|---|---|---|---|---|---|---|
| Single model, prefix and later data scored apart + alignment + cross-channel views | 0.751 | 0.748 | 0.966 | 0.877 | 0.623 | 0.524 | +0.248 | +0.196 to +0.305 | 0.0000 | 39 / 4 |
| Single model, prefix and later data scored apart + cross-channel views | 0.750 | 0.747 | 0.967 | 0.877 | 0.623 | 0.522 | +0.248 | +0.195 to +0.305 | 0.0000 | 39 / 5 |
| Post-hoc variant: mean of four models, prefix and later data scored apart + alignment | 0.741 | 0.732 | 0.881 | 0.898 | 0.614 | 0.536 | +0.239 | +0.185 to +0.296 | 0.0000 | 40 / 4 |
| Single model, prefix and later data scored apart | 0.732 | 0.728 | 0.898 | 0.896 | 0.581 | 0.534 | +0.230 | +0.178 to +0.284 | 0.0000 | 39 / 4 |
| Post-hoc variant: single model, prefix and later data scored apart + alignment | 0.731 | 0.726 | 0.887 | 0.896 | 0.583 | 0.537 | +0.229 | +0.177 to +0.282 | 0.0000 | 40 / 3 |
| Single model, no query window across the prefix boundary | 0.650 | 0.651 | 0.828 | 0.863 | 0.435 | 0.480 | +0.148 | +0.109 to +0.189 | 0.0000 | 38 / 2 |
| Single model + cross-channel residual views (ridge 0.1) | 0.585 | 0.593 | 0.813 | 0.773 | 0.363 | 0.423 | +0.083 | +0.041 to +0.128 | 0.0002 | 29 / 8 |
| Moving variance (96) | 0.555 | 0.555 | 0.825 | 0.729 | 0.371 | 0.294 | +0.053 | -0.002 to +0.105 | 0.0730 | 23 / 18 |
| AxonAD (trained per series on the prefix, TSB-AD hyperparameters) | 0.543 | 0.547 | 0.752 | 0.699 | 0.364 | 0.375 | +0.041 | -0.009 to +0.086 | 0.1542 | 25 / 18 |
| PCA | 0.511 | 0.514 | 0.775 | 0.692 | 0.307 | 0.283 | +0.009 | -0.048 to +0.064 | 0.8038 | 20 / 21 |
| Ours, single model (seed 0), frozen inference + prefix calibration + RMS over channels | 0.502 | 0.506 | 0.687 | 0.662 | 0.326 | 0.349 | | | | |
| Ours, mean of four models, frozen inference + prefix calibration + RMS over channels | 0.493 | 0.493 | 0.659 | 0.649 | 0.333 | 0.331 | -0.010 | -0.019 to -0.001 | 0.1410 | 7 / 16 |
| Constant score | 0.088 | 0.092 | 0.137 | 0.067 | 0.083 | 0.081 | -0.415 | -0.486 to -0.347 | 0.0000 | 0 / 42 |

## Split chunks_1024: 65 series, metric on the points after the prefix

| Entry | Mean over series | Mean over versions | 2007 (10) | 2103 (25) | 2204 (20) | 2305 (10) | Difference | 95% CI | p | Wins / losses |
|---|---|---|---|---|---|---|---|---|---|---|
| Single model, prefix and later data scored apart + alignment + cross-channel views | 0.860 | 0.852 | 0.941 | 0.981 | 0.708 | 0.777 | +0.426 | +0.355 to +0.495 | 0.0000 | 58 / 5 |
| Post-hoc variant: mean of four models, prefix and later data scored apart + alignment | 0.851 | 0.846 | 0.947 | 0.988 | 0.666 | 0.784 | +0.418 | +0.341 to +0.491 | 0.0000 | 58 / 3 |
| Single model, prefix and later data scored apart + cross-channel views | 0.850 | 0.844 | 0.940 | 0.981 | 0.678 | 0.777 | +0.417 | +0.344 to +0.485 | 0.0000 | 58 / 5 |
| Post-hoc variant: single model, prefix and later data scored apart + alignment | 0.845 | 0.838 | 0.938 | 0.982 | 0.663 | 0.770 | +0.411 | +0.336 to +0.483 | 0.0000 | 58 / 3 |
| Single model, prefix and later data scored apart | 0.838 | 0.832 | 0.936 | 0.982 | 0.641 | 0.770 | +0.404 | +0.329 to +0.478 | 0.0000 | 57 / 3 |
| Moving variance (96) | 0.635 | 0.628 | 0.819 | 0.775 | 0.454 | 0.463 | +0.202 | +0.140 to +0.264 | 0.0000 | 43 / 12 |
| AxonAD (trained per series on the prefix, TSB-AD hyperparameters) | 0.619 | 0.643 | 0.841 | 0.735 | 0.348 | 0.648 | +0.185 | +0.094 to +0.272 | 0.0001 | 42 / 18 |
| PCA | 0.611 | 0.609 | 0.764 | 0.788 | 0.354 | 0.530 | +0.178 | +0.090 to +0.261 | 0.0002 | 40 / 19 |
| Single model + cross-channel residual views (ridge 0.1) | 0.597 | 0.582 | 0.643 | 0.752 | 0.425 | 0.508 | +0.164 | +0.112 to +0.221 | 0.0000 | 40 / 8 |
| Single model, no query window across the prefix boundary | 0.585 | 0.561 | 0.586 | 0.690 | 0.524 | 0.442 | +0.151 | +0.116 to +0.191 | 0.0000 | 49 / 1 |
| Ours, single model (seed 0), frozen inference + prefix calibration + RMS over channels | 0.433 | 0.423 | 0.461 | 0.487 | 0.396 | 0.346 | | | | |
| Ours, mean of four models, frozen inference + prefix calibration + RMS over channels | 0.429 | 0.412 | 0.426 | 0.495 | 0.398 | 0.328 | -0.004 | -0.012 to +0.003 | 0.0857 | 13 / 21 |
| Constant score | 0.114 | 0.124 | 0.176 | 0.092 | 0.110 | 0.117 | -0.319 | -0.390 to -0.248 | 0.0000 | 10 / 52 |

