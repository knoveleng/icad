<!-- Rendered from heldout.json; regenerate, do not edit. -->

# Held-out TAB series: ours against baselines run by us

Mean VUS-PR on the test split; every detector reads TAB's train split as the prefix. Entries of ours were fixed before this one run, except the post-hoc variants (Post-hoc variant: mean of four models + operating-point alignment, Post-hoc variant: single model (seed 0) + operating-point alignment, Post-hoc variant: one model distilled from the four + operating-point alignment, Post-hoc variant: one model distilled from the four (student seed 4) + operating-point alignment, Post-hoc variant: mean of four models, prefix and later data scored apart + alignment, Post-hoc variant: single model, prefix and later data scored apart + alignment): those were developed after it, on other data, in response to its result, and run once. A method covers fewer series where it failed.

## Track TU: 184 series (GAIA 184)

| Method | Series | Mean over series | 95% CI | Clean prefix (141) | GAIA |
|---|---|---|---|---|---|
| **Post-hoc variant: mean of four models, prefix and later data scored apart + alignment** | 184 | 0.719 | 0.679–0.758 | 0.729 | 0.719 |
| **Ours, mean of four models, frozen inference + prefix calibration + RMS over channels** | 184 | 0.718 | 0.679–0.757 | 0.730 | 0.718 |
| **Post-hoc variant: single model, prefix and later data scored apart + alignment** | 184 | 0.707 | 0.665–0.748 | 0.723 | 0.707 |
| **Ours, single model (seed 0), frozen inference + prefix calibration + RMS over channels** | 184 | 0.707 | 0.664–0.748 | 0.723 | 0.707 |
| **Ours, one model distilled from the four (half teachers, half labels), frozen inference settings** | 184 | 0.699 | 0.658–0.739 | 0.716 | 0.699 |
| **Ours, one model distilled from the four (half teachers, half labels), student seed 4** | 184 | 0.681 | 0.643–0.720 | 0.699 | 0.681 |
| Syntropic (prefix statistics + Time-RCD) | 184 | 0.571 | 0.527–0.610 | 0.563 | 0.571 |
| MOMENT (zero-shot, reconstruction error) | 184 | 0.525 | 0.473–0.572 | 0.491 | 0.525 |
| TimesFM (zero-shot, one-step forecast error) | 184 | 0.492 | 0.442–0.541 | 0.461 | 0.492 |
| Moving variance (96) | 184 | 0.475 | 0.428–0.520 | 0.449 | 0.475 |
| Time-RCD (zero-shot) | 184 | 0.472 | 0.427–0.517 | 0.477 | 0.472 |
| SR | 183 | 0.435 | 0.393–0.480 | 0.394 | 0.435 |
| TSPulse (zero-shot) | 184 | 0.425 | 0.386–0.465 | 0.391 | 0.425 |
| CNN (trained per series on the prefix, TSB-AD hyperparameters) | 184 | 0.395 | 0.347–0.441 | 0.366 | 0.395 |
| LSTMAD (trained per series on the prefix, TSB-AD hyperparameters) | 184 | 0.378 | 0.330–0.425 | 0.351 | 0.378 |
| Squared difference | 184 | 0.351 | 0.308–0.396 | 0.304 | 0.351 |
| POLY | 184 | 0.318 | 0.291–0.343 | 0.300 | 0.318 |
| OmniAnomaly (trained per series on the prefix, TSB-AD hyperparameters) | 184 | 0.301 | 0.256–0.348 | 0.274 | 0.301 |
| AxonAD (trained per series on the prefix, TSB-AD hyperparameters) | 184 | 0.282 | 0.244–0.319 | 0.282 | 0.282 |
| Sub-PCA | 184 | 0.258 | 0.225–0.293 | 0.244 | 0.258 |
| KShapeAD | 184 | 0.247 | 0.204–0.293 | 0.262 | 0.247 |
| Chronos (zero-shot, one-step forecast error) | 184 | 0.215 | 0.183–0.250 | 0.168 | 0.215 |
| Random score | 184 | 0.051 | 0.043–0.060 | 0.045 | 0.051 |
| Constant score | 184 | 0.047 | 0.039–0.056 | 0.041 | 0.047 |

### Cost on track TU

Detector run only, on this machine (one 24 GB GPU); for methods trained per series the time includes that training. CPU methods ran several series in parallel (workers), so their times are per series under that load.

| Method | Mean s per series | Points per s | Peak GPU MB | Parallel workers |
|---|---|---|---|---|
| Post-hoc variant: mean of four models, prefix and later data scored apart + alignment | 1.33 | 7346 | 118 | 1 |
| Ours, mean of four models, frozen inference + prefix calibration + RMS over channels | 1.13 | 8654 | 118 | 1 |
| Post-hoc variant: single model, prefix and later data scored apart + alignment | 0.33 | 29749 | 87 | 1 |
| Ours, single model (seed 0), frozen inference + prefix calibration + RMS over channels | 0.29 | 34115 | 87 | 1 |
| Ours, one model distilled from the four (half teachers, half labels), frozen inference settings | 0.29 | 34064 | 87 | 1 |
| Ours, one model distilled from the four (half teachers, half labels), student seed 4 | 0.29 | 34241 | 87 | 1 |
| Syntropic (prefix statistics + Time-RCD) | 0.35 | 28131 | 575 | 1 |
| MOMENT (zero-shot, reconstruction error) | 3.64 | 2687 | 489 | 1 |
| TimesFM (zero-shot, one-step forecast error) | 5.17 | 1890 | 810 | 1 |
| Moving variance (96) | 0.00 | 24289930 |  | 3 |
| Time-RCD (zero-shot) | 0.54 | 18099 | 575 | 1 |
| SR | 0.01 | 942048 |  | 3 |
| TSPulse (zero-shot) | 2.62 | 3726 | 204 | 1 |
| CNN (trained per series on the prefix, TSB-AD hyperparameters) | 0.20 | 49642 | 21 | 1 |
| LSTMAD (trained per series on the prefix, TSB-AD hyperparameters) | 0.34 | 28455 | 51 | 1 |
| Squared difference | 0.00 | 78509208 |  | 3 |
| POLY | 0.04 | 258332 |  | 3 |
| OmniAnomaly (trained per series on the prefix, TSB-AD hyperparameters) | 3.15 | 3100 | 24 | 1 |
| AxonAD (trained per series on the prefix, TSB-AD hyperparameters) | 0.66 | 14812 | 218 | 1 |
| Sub-PCA | 0.16 | 62306 |  | 3 |
| KShapeAD | 16.17 | 605 |  | 3 |
| Chronos (zero-shot, one-step forecast error) | 14.58 | 671 | 5582 | 1 |
| Random score | 0.00 | 126915021 |  | 3 |
| Constant score | 0.00 | 2132527550 |  | 3 |

### Ours, mean of four models, frozen inference + prefix calibration + RMS over channels: paired differences on track TU

Ours minus the baseline per series; wins and losses beyond 0.01.

| Against | Series | Difference | 95% CI | p | Wins / losses |
|---|---|---|---|---|---|
| Syntropic (prefix statistics + Time-RCD) | 184 | +0.148 | +0.100 to +0.200 | 0.0000 | 124 / 51 |
| MOMENT (zero-shot, reconstruction error) | 184 | +0.193 | +0.134 to +0.252 | 0.0000 | 121 / 56 |
| TimesFM (zero-shot, one-step forecast error) | 184 | +0.226 | +0.168 to +0.285 | 0.0000 | 123 / 41 |
| Moving variance (96) | 184 | +0.243 | +0.186 to +0.299 | 0.0000 | 130 / 47 |
| Time-RCD (zero-shot) | 184 | +0.246 | +0.192 to +0.302 | 0.0000 | 132 / 45 |
| SR | 183 | +0.287 | +0.236 to +0.338 | 0.0000 | 145 / 27 |
| TSPulse (zero-shot) | 184 | +0.293 | +0.242 to +0.345 | 0.0000 | 153 / 28 |
| CNN (trained per series on the prefix, TSB-AD hyperparameters) | 184 | +0.323 | +0.268 to +0.378 | 0.0000 | 145 / 28 |
| LSTMAD (trained per series on the prefix, TSB-AD hyperparameters) | 184 | +0.341 | +0.283 to +0.398 | 0.0000 | 147 / 22 |
| Squared difference | 184 | +0.367 | +0.311 to +0.424 | 0.0000 | 157 / 20 |
| POLY | 184 | +0.400 | +0.352 to +0.448 | 0.0000 | 156 / 24 |
| OmniAnomaly (trained per series on the prefix, TSB-AD hyperparameters) | 184 | +0.417 | +0.359 to +0.472 | 0.0000 | 156 / 17 |
| AxonAD (trained per series on the prefix, TSB-AD hyperparameters) | 184 | +0.436 | +0.387 to +0.481 | 0.0000 | 164 / 17 |
| Sub-PCA | 184 | +0.460 | +0.405 to +0.511 | 0.0000 | 155 / 27 |
| KShapeAD | 184 | +0.471 | +0.420 to +0.526 | 0.0000 | 161 / 14 |
| Chronos (zero-shot, one-step forecast error) | 184 | +0.503 | +0.454 to +0.554 | 0.0000 | 172 / 9 |
| Random score | 184 | +0.667 | +0.628 to +0.707 | 0.0000 | 183 / 1 |
| Constant score | 184 | +0.671 | +0.632 to +0.711 | 0.0000 | 183 / 1 |

### Ours, single model (seed 0), frozen inference + prefix calibration + RMS over channels: paired differences on track TU

Ours minus the baseline per series; wins and losses beyond 0.01.

| Against | Series | Difference | 95% CI | p | Wins / losses |
|---|---|---|---|---|---|
| Syntropic (prefix statistics + Time-RCD) | 184 | +0.136 | +0.088 to +0.187 | 0.0000 | 120 / 56 |
| MOMENT (zero-shot, reconstruction error) | 184 | +0.181 | +0.125 to +0.239 | 0.0000 | 120 / 60 |
| TimesFM (zero-shot, one-step forecast error) | 184 | +0.214 | +0.158 to +0.274 | 0.0000 | 114 / 57 |
| Moving variance (96) | 184 | +0.232 | +0.177 to +0.287 | 0.0000 | 127 / 55 |
| Time-RCD (zero-shot) | 184 | +0.235 | +0.178 to +0.292 | 0.0000 | 125 / 49 |
| SR | 183 | +0.273 | +0.222 to +0.326 | 0.0000 | 134 / 34 |
| TSPulse (zero-shot) | 184 | +0.282 | +0.232 to +0.330 | 0.0000 | 153 / 31 |
| CNN (trained per series on the prefix, TSB-AD hyperparameters) | 184 | +0.312 | +0.256 to +0.366 | 0.0000 | 138 / 29 |
| LSTMAD (trained per series on the prefix, TSB-AD hyperparameters) | 184 | +0.329 | +0.272 to +0.389 | 0.0000 | 139 / 27 |
| Squared difference | 184 | +0.355 | +0.299 to +0.412 | 0.0000 | 146 / 33 |
| POLY | 184 | +0.389 | +0.340 to +0.437 | 0.0000 | 150 / 30 |
| OmniAnomaly (trained per series on the prefix, TSB-AD hyperparameters) | 184 | +0.405 | +0.344 to +0.460 | 0.0000 | 149 / 20 |
| AxonAD (trained per series on the prefix, TSB-AD hyperparameters) | 184 | +0.425 | +0.376 to +0.471 | 0.0000 | 164 / 19 |
| Sub-PCA | 184 | +0.448 | +0.391 to +0.500 | 0.0000 | 151 / 30 |
| KShapeAD | 184 | +0.459 | +0.409 to +0.513 | 0.0000 | 156 / 18 |
| Chronos (zero-shot, one-step forecast error) | 184 | +0.491 | +0.442 to +0.545 | 0.0000 | 166 / 15 |
| Random score | 184 | +0.656 | +0.613 to +0.697 | 0.0000 | 180 / 1 |
| Constant score | 184 | +0.660 | +0.618 to +0.700 | 0.0000 | 180 / 1 |

### Ours, one model distilled from the four (half teachers, half labels), frozen inference settings: paired differences on track TU

Ours minus the baseline per series; wins and losses beyond 0.01.

| Against | Series | Difference | 95% CI | p | Wins / losses |
|---|---|---|---|---|---|
| Syntropic (prefix statistics + Time-RCD) | 184 | +0.129 | +0.080 to +0.178 | 0.0000 | 123 / 49 |
| MOMENT (zero-shot, reconstruction error) | 184 | +0.174 | +0.114 to +0.231 | 0.0000 | 114 / 61 |
| TimesFM (zero-shot, one-step forecast error) | 184 | +0.207 | +0.150 to +0.266 | 0.0000 | 119 / 47 |
| Moving variance (96) | 184 | +0.224 | +0.166 to +0.279 | 0.0000 | 123 / 54 |
| Time-RCD (zero-shot) | 184 | +0.227 | +0.174 to +0.282 | 0.0000 | 123 / 52 |
| SR | 183 | +0.267 | +0.214 to +0.319 | 0.0000 | 147 / 26 |
| TSPulse (zero-shot) | 184 | +0.274 | +0.222 to +0.322 | 0.0000 | 148 / 35 |
| CNN (trained per series on the prefix, TSB-AD hyperparameters) | 184 | +0.304 | +0.248 to +0.358 | 0.0000 | 139 / 31 |
| LSTMAD (trained per series on the prefix, TSB-AD hyperparameters) | 184 | +0.322 | +0.263 to +0.379 | 0.0000 | 144 / 24 |
| Squared difference | 184 | +0.348 | +0.292 to +0.405 | 0.0000 | 156 / 21 |
| POLY | 184 | +0.381 | +0.335 to +0.428 | 0.0000 | 157 / 25 |
| OmniAnomaly (trained per series on the prefix, TSB-AD hyperparameters) | 184 | +0.398 | +0.339 to +0.453 | 0.0000 | 153 / 21 |
| AxonAD (trained per series on the prefix, TSB-AD hyperparameters) | 184 | +0.417 | +0.368 to +0.462 | 0.0000 | 168 / 13 |
| Sub-PCA | 184 | +0.441 | +0.387 to +0.491 | 0.0000 | 157 / 26 |
| KShapeAD | 184 | +0.452 | +0.399 to +0.506 | 0.0000 | 156 / 19 |
| Chronos (zero-shot, one-step forecast error) | 184 | +0.484 | +0.432 to +0.539 | 0.0000 | 168 / 14 |
| Random score | 184 | +0.648 | +0.606 to +0.689 | 0.0000 | 181 / 2 |
| Constant score | 184 | +0.652 | +0.609 to +0.692 | 0.0000 | 181 / 2 |

### Ours, one model distilled from the four (half teachers, half labels), student seed 4: paired differences on track TU

Ours minus the baseline per series; wins and losses beyond 0.01.

| Against | Series | Difference | 95% CI | p | Wins / losses |
|---|---|---|---|---|---|
| Syntropic (prefix statistics + Time-RCD) | 184 | +0.111 | +0.064 to +0.159 | 0.0000 | 113 / 63 |
| MOMENT (zero-shot, reconstruction error) | 184 | +0.156 | +0.097 to +0.214 | 0.0000 | 111 / 68 |
| TimesFM (zero-shot, one-step forecast error) | 184 | +0.189 | +0.130 to +0.248 | 0.0000 | 114 / 55 |
| Moving variance (96) | 184 | +0.206 | +0.149 to +0.260 | 0.0000 | 116 / 62 |
| Time-RCD (zero-shot) | 184 | +0.209 | +0.157 to +0.262 | 0.0000 | 120 / 53 |
| SR | 183 | +0.250 | +0.195 to +0.303 | 0.0000 | 136 / 37 |
| TSPulse (zero-shot) | 184 | +0.256 | +0.207 to +0.305 | 0.0000 | 132 / 45 |
| CNN (trained per series on the prefix, TSB-AD hyperparameters) | 184 | +0.287 | +0.231 to +0.341 | 0.0000 | 139 / 35 |
| LSTMAD (trained per series on the prefix, TSB-AD hyperparameters) | 184 | +0.304 | +0.248 to +0.360 | 0.0000 | 138 / 29 |
| Squared difference | 184 | +0.330 | +0.276 to +0.386 | 0.0000 | 150 / 27 |
| POLY | 184 | +0.364 | +0.317 to +0.410 | 0.0000 | 153 / 26 |
| OmniAnomaly (trained per series on the prefix, TSB-AD hyperparameters) | 184 | +0.380 | +0.323 to +0.434 | 0.0000 | 147 / 24 |
| AxonAD (trained per series on the prefix, TSB-AD hyperparameters) | 184 | +0.399 | +0.355 to +0.440 | 0.0000 | 165 / 16 |
| Sub-PCA | 184 | +0.423 | +0.371 to +0.472 | 0.0000 | 157 / 25 |
| KShapeAD | 184 | +0.434 | +0.383 to +0.486 | 0.0000 | 157 / 15 |
| Chronos (zero-shot, one-step forecast error) | 184 | +0.466 | +0.415 to +0.518 | 0.0000 | 167 / 11 |
| Random score | 184 | +0.630 | +0.592 to +0.668 | 0.0000 | 181 / 2 |
| Constant score | 184 | +0.634 | +0.595 to +0.672 | 0.0000 | 181 / 2 |

### Post-hoc variant: mean of four models, prefix and later data scored apart + alignment: paired differences on track TU

Ours minus the baseline per series; wins and losses beyond 0.01.

| Against | Series | Difference | 95% CI | p | Wins / losses |
|---|---|---|---|---|---|
| Syntropic (prefix statistics + Time-RCD) | 184 | +0.148 | +0.099 to +0.200 | 0.0000 | 124 / 51 |
| MOMENT (zero-shot, reconstruction error) | 184 | +0.193 | +0.135 to +0.252 | 0.0000 | 123 / 56 |
| TimesFM (zero-shot, one-step forecast error) | 184 | +0.226 | +0.168 to +0.285 | 0.0000 | 123 / 44 |
| Moving variance (96) | 184 | +0.244 | +0.186 to +0.300 | 0.0000 | 130 / 47 |
| Time-RCD (zero-shot) | 184 | +0.247 | +0.192 to +0.303 | 0.0000 | 130 / 47 |
| SR | 183 | +0.287 | +0.237 to +0.339 | 0.0000 | 144 / 28 |
| TSPulse (zero-shot) | 184 | +0.294 | +0.242 to +0.345 | 0.0000 | 150 / 31 |
| CNN (trained per series on the prefix, TSB-AD hyperparameters) | 184 | +0.324 | +0.267 to +0.379 | 0.0000 | 145 / 28 |
| LSTMAD (trained per series on the prefix, TSB-AD hyperparameters) | 184 | +0.341 | +0.283 to +0.399 | 0.0000 | 146 / 20 |
| Squared difference | 184 | +0.367 | +0.310 to +0.425 | 0.0000 | 153 / 23 |
| POLY | 184 | +0.401 | +0.353 to +0.449 | 0.0000 | 154 / 27 |
| OmniAnomaly (trained per series on the prefix, TSB-AD hyperparameters) | 184 | +0.417 | +0.359 to +0.472 | 0.0000 | 155 / 15 |
| AxonAD (trained per series on the prefix, TSB-AD hyperparameters) | 184 | +0.437 | +0.387 to +0.482 | 0.0000 | 164 / 17 |
| Sub-PCA | 184 | +0.460 | +0.404 to +0.512 | 0.0000 | 155 / 27 |
| KShapeAD | 184 | +0.471 | +0.419 to +0.527 | 0.0000 | 161 / 14 |
| Chronos (zero-shot, one-step forecast error) | 184 | +0.503 | +0.454 to +0.553 | 0.0000 | 171 / 10 |
| Random score | 184 | +0.668 | +0.628 to +0.707 | 0.0000 | 183 / 1 |
| Constant score | 184 | +0.672 | +0.632 to +0.711 | 0.0000 | 183 / 1 |

### Post-hoc variant: single model, prefix and later data scored apart + alignment: paired differences on track TU

Ours minus the baseline per series; wins and losses beyond 0.01.

| Against | Series | Difference | 95% CI | p | Wins / losses |
|---|---|---|---|---|---|
| Syntropic (prefix statistics + Time-RCD) | 184 | +0.137 | +0.088 to +0.189 | 0.0000 | 121 / 55 |
| MOMENT (zero-shot, reconstruction error) | 184 | +0.182 | +0.125 to +0.239 | 0.0000 | 122 / 56 |
| TimesFM (zero-shot, one-step forecast error) | 184 | +0.215 | +0.159 to +0.275 | 0.0000 | 116 / 52 |
| Moving variance (96) | 184 | +0.232 | +0.176 to +0.287 | 0.0000 | 127 / 54 |
| Time-RCD (zero-shot) | 184 | +0.235 | +0.179 to +0.292 | 0.0000 | 125 / 49 |
| SR | 183 | +0.274 | +0.224 to +0.326 | 0.0000 | 134 / 34 |
| TSPulse (zero-shot) | 184 | +0.282 | +0.233 to +0.331 | 0.0000 | 153 / 31 |
| CNN (trained per series on the prefix, TSB-AD hyperparameters) | 184 | +0.312 | +0.257 to +0.367 | 0.0000 | 140 / 29 |
| LSTMAD (trained per series on the prefix, TSB-AD hyperparameters) | 184 | +0.330 | +0.272 to +0.389 | 0.0000 | 139 / 25 |
| Squared difference | 184 | +0.356 | +0.300 to +0.413 | 0.0000 | 146 / 33 |
| POLY | 184 | +0.389 | +0.341 to +0.438 | 0.0000 | 150 / 31 |
| OmniAnomaly (trained per series on the prefix, TSB-AD hyperparameters) | 184 | +0.406 | +0.345 to +0.461 | 0.0000 | 151 / 18 |
| AxonAD (trained per series on the prefix, TSB-AD hyperparameters) | 184 | +0.425 | +0.377 to +0.472 | 0.0000 | 164 / 19 |
| Sub-PCA | 184 | +0.449 | +0.391 to +0.501 | 0.0000 | 151 / 30 |
| KShapeAD | 184 | +0.460 | +0.409 to +0.515 | 0.0000 | 156 / 17 |
| Chronos (zero-shot, one-step forecast error) | 184 | +0.492 | +0.443 to +0.545 | 0.0000 | 166 / 16 |
| Random score | 184 | +0.656 | +0.614 to +0.698 | 0.0000 | 180 / 1 |
| Constant score | 184 | +0.660 | +0.619 to +0.701 | 0.0000 | 180 / 1 |

## Track TM: 47 series (SKAB 34, ASD 12, PUMP 1)

| Method | Series | Mean over series | 95% CI | Mean over datasets | Clean prefix (47) | SKAB | ASD | PUMP |
|---|---|---|---|---|---|---|---|---|
| AxonAD (trained per series on the prefix, TSB-AD hyperparameters) | 47 | 0.526 | 0.443–0.613 | 0.483 | 0.526 | 0.627 | 0.236 | 0.586 |
| PCA | 46 | 0.512 | 0.424–0.603 | 0.401 | 0.512 | 0.632 | 0.170 |  |
| **Post-hoc variant: mean of four models, prefix and later data scored apart + alignment** | 47 | 0.506 | 0.434–0.584 | 0.606 | 0.506 | 0.500 | 0.494 | 0.825 |
| **Post-hoc variant: single model, prefix and later data scored apart + alignment** | 47 | 0.455 | 0.388–0.530 | 0.587 | 0.455 | 0.429 | 0.497 | 0.834 |
| CNN (trained per series on the prefix, TSB-AD hyperparameters) | 47 | 0.443 | 0.379–0.511 | 0.469 | 0.443 | 0.502 | 0.257 | 0.648 |
| LSTMAD (trained per series on the prefix, TSB-AD hyperparameters) | 47 | 0.433 | 0.361–0.512 | 0.327 | 0.433 | 0.508 | 0.236 | 0.236 |
| OmniAnomaly (trained per series on the prefix, TSB-AD hyperparameters) | 47 | 0.417 | 0.344–0.500 | 0.310 | 0.417 | 0.518 | 0.145 | 0.267 |
| **Post-hoc variant: single model (seed 0) + operating-point alignment** | 47 | 0.384 | 0.318–0.453 | 0.543 | 0.384 | 0.348 | 0.448 | 0.833 |
| Time-RCD (zero-shot, univariate checkpoint per channel, mean over channels) | 47 | 0.381 | 0.321–0.451 | 0.275 | 0.381 | 0.433 | 0.253 | 0.139 |
| **Ours, single model (seed 0), frozen inference + prefix calibration + RMS over channels** | 47 | 0.377 | 0.312–0.443 | 0.538 | 0.377 | 0.338 | 0.448 | 0.828 |
| Time-RCD (zero-shot, multivariate checkpoint) | 46 | 0.370 | 0.301–0.446 | 0.374 | 0.370 | 0.366 | 0.382 |  |
| **Post-hoc variant: mean of four models + operating-point alignment** | 47 | 0.367 | 0.306–0.432 | 0.533 | 0.367 | 0.332 | 0.429 | 0.839 |
| Syntropic (prefix statistics + Time-RCD, per channel, mean over channels; reads the train split) | 47 | 0.362 | 0.312–0.418 | 0.332 | 0.362 | 0.403 | 0.246 | 0.347 |
| **Post-evaluation variant: single model (seed 0), channels with fewer than 32 distinct values left out** | 47 | 0.361 | 0.301–0.425 | 0.517 | 0.361 | 0.339 | 0.385 | 0.828 |
| **Ours, mean of four models, frozen inference + prefix calibration + RMS over channels** | 47 | 0.361 | 0.302–0.422 | 0.524 | 0.361 | 0.323 | 0.429 | 0.820 |
| **Post-hoc variant: one model distilled from the four (student seed 4) + operating-point alignment** | 47 | 0.358 | 0.299–0.419 | 0.529 | 0.358 | 0.322 | 0.416 | 0.849 |
| MOMENT (zero-shot, per channel, mean over channels) | 47 | 0.355 | 0.307–0.408 | 0.254 | 0.355 | 0.401 | 0.245 | 0.118 |
| **Post-hoc variant: one model distilled from the four + operating-point alignment** | 47 | 0.350 | 0.293–0.411 | 0.514 | 0.350 | 0.319 | 0.401 | 0.822 |
| **Ours, one model distilled from the four (half teachers, half labels), student seed 4** | 47 | 0.350 | 0.294–0.410 | 0.526 | 0.350 | 0.312 | 0.416 | 0.849 |
| Moving variance (96) | 47 | 0.346 | 0.291–0.405 | 0.241 | 0.346 | 0.409 | 0.186 | 0.128 |
| **Post-evaluation variant: mean of four models, channels with fewer than 32 distinct values left out** | 47 | 0.346 | 0.291–0.404 | 0.504 | 0.346 | 0.323 | 0.369 | 0.820 |
| **Ours, one model distilled from the four (half teachers, half labels), frozen inference settings** | 47 | 0.344 | 0.288–0.404 | 0.511 | 0.344 | 0.310 | 0.401 | 0.821 |
| TSPulse (zero-shot) | 47 | 0.339 | 0.293–0.391 | 0.253 | 0.339 | 0.368 | 0.275 | 0.116 |
| **Post-evaluation variant: one model distilled from the four (student seed 4), channels with fewer than 32 distinct values left out** | 47 | 0.334 | 0.283–0.388 | 0.505 | 0.334 | 0.312 | 0.354 | 0.849 |
| **Post-evaluation variant: one model distilled from the four, channels with fewer than 32 distinct values left out** | 47 | 0.330 | 0.278–0.387 | 0.493 | 0.330 | 0.310 | 0.347 | 0.821 |
| TimesFM (zero-shot, per channel, mean over channels) | 47 | 0.309 | 0.279–0.340 | 0.225 | 0.309 | 0.361 | 0.178 | 0.135 |
| Chronos (zero-shot, per channel, mean over channels) | 47 | 0.304 | 0.271–0.335 | 0.217 | 0.304 | 0.361 | 0.154 | 0.136 |
| Squared difference | 47 | 0.298 | 0.265–0.331 | 0.204 | 0.298 | 0.361 | 0.134 | 0.117 |
| Random score | 47 | 0.284 | 0.243–0.323 | 0.178 | 0.284 | 0.366 | 0.065 | 0.102 |
| Constant score | 47 | 0.277 | 0.239–0.316 | 0.174 | 0.277 | 0.359 | 0.062 | 0.103 |

### Cost on track TM

Detector run only, on this machine (one 24 GB GPU); for methods trained per series the time includes that training. CPU methods ran several series in parallel (workers), so their times are per series under that load.

| Method | Mean s per series | Points per s | Peak GPU MB | Parallel workers |
|---|---|---|---|---|
| AxonAD (trained per series on the prefix, TSB-AD hyperparameters) | 15.26 | 1020 | 224 | 1 |
| PCA | 1.35 | 8256 |  | 1 |
| Post-hoc variant: mean of four models, prefix and later data scored apart + alignment | 10.75 | 1448 | 1363 | 1 |
| Post-hoc variant: single model, prefix and later data scored apart + alignment | 2.82 | 5526 | 1332 | 1 |
| CNN (trained per series on the prefix, TSB-AD hyperparameters) | 1.60 | 9758 | 22 | 1 |
| LSTMAD (trained per series on the prefix, TSB-AD hyperparameters) | 7.63 | 2040 | 83 | 1 |
| OmniAnomaly (trained per series on the prefix, TSB-AD hyperparameters) | 21.84 | 713 | 130 | 1 |
| Post-hoc variant: single model (seed 0) + operating-point alignment | 4.72 | 3300 | 1332 | 1 |
| Time-RCD (zero-shot, univariate checkpoint per channel, mean over channels) | 5.98 | 2604 | 1183 | 1 |
| Ours, single model (seed 0), frozen inference + prefix calibration + RMS over channels | 3.72 | 4190 | 1332 | 1 |
| Time-RCD (zero-shot, multivariate checkpoint) | 0.54 | 20741 | 22032 | 1 |
| Post-hoc variant: mean of four models + operating-point alignment | 18.95 | 822 | 1363 | 1 |
| Syntropic (prefix statistics + Time-RCD, per channel, mean over channels; reads the train split) | 8.45 | 1843 | 1183 | 1 |
| Post-evaluation variant: single model (seed 0), channels with fewer than 32 distinct values left out | 3.72 | 4180 | 1332 | 1 |
| Ours, mean of four models, frozen inference + prefix calibration + RMS over channels | 14.89 | 1045 | 1363 | 1 |
| Post-hoc variant: one model distilled from the four (student seed 4) + operating-point alignment | 4.75 | 3278 | 1332 | 1 |
| MOMENT (zero-shot, per channel, mean over channels) | 80.67 | 193 | 489 | 1 |
| Post-hoc variant: one model distilled from the four + operating-point alignment | 4.77 | 3262 | 1332 | 1 |
| Ours, one model distilled from the four (half teachers, half labels), student seed 4 | 3.74 | 4159 | 1332 | 1 |
| Moving variance (96) | 0.01 | 2302022 |  | 2 |
| Post-evaluation variant: mean of four models, channels with fewer than 32 distinct values left out | 13.89 | 1121 | 1363 | 1 |
| Ours, one model distilled from the four (half teachers, half labels), frozen inference settings | 3.73 | 4170 | 1332 | 1 |
| TSPulse (zero-shot) | 113.81 | 137 | 8612 | 1 |
| Post-evaluation variant: one model distilled from the four (student seed 4), channels with fewer than 32 distinct values left out | 3.51 | 4435 | 1332 | 1 |
| Post-evaluation variant: one model distilled from the four, channels with fewer than 32 distinct values left out | 3.49 | 4454 | 1332 | 1 |
| TimesFM (zero-shot, per channel, mean over channels) | 402.67 | 39 | 810 | 1 |
| Chronos (zero-shot, per channel, mean over channels) | 923.53 | 17 | 5582 | 1 |
| Squared difference | 0.00 | 5869389 |  | 2 |
| Random score | 0.00 | 139802925 |  | 2 |
| Constant score | 0.00 | 1765355239 |  | 3 |

### Ours, mean of four models, frozen inference + prefix calibration + RMS over channels: paired differences on track TM

Ours minus the baseline per series; wins and losses beyond 0.01.

| Against | Series | Difference | 95% CI | p | Wins / losses |
|---|---|---|---|---|---|
| AxonAD (trained per series on the prefix, TSB-AD hyperparameters) | 47 | -0.165 | -0.255 to -0.080 | 0.0003 | 10 / 37 |
| PCA | 46 | -0.161 | -0.256 to -0.071 | 0.0012 | 10 / 34 |
| CNN (trained per series on the prefix, TSB-AD hyperparameters) | 47 | -0.082 | -0.144 to -0.018 | 0.0041 | 11 / 36 |
| LSTMAD (trained per series on the prefix, TSB-AD hyperparameters) | 47 | -0.072 | -0.146 to +0.001 | 0.0107 | 11 / 36 |
| OmniAnomaly (trained per series on the prefix, TSB-AD hyperparameters) | 47 | -0.057 | -0.133 to +0.023 | 0.0529 | 13 / 32 |
| Time-RCD (zero-shot, univariate checkpoint per channel, mean over channels) | 47 | -0.021 | -0.086 to +0.041 | 0.1353 | 13 / 26 |
| Time-RCD (zero-shot, multivariate checkpoint) | 46 | -0.020 | -0.067 to +0.030 | 0.5514 | 9 / 13 |
| Syntropic (prefix statistics + Time-RCD, per channel, mean over channels; reads the train split) | 47 | -0.001 | -0.061 to +0.060 | 0.6257 | 18 / 26 |
| MOMENT (zero-shot, per channel, mean over channels) | 47 | +0.006 | -0.055 to +0.071 | 0.1591 | 12 / 33 |
| Moving variance (96) | 47 | +0.014 | -0.053 to +0.085 | 0.4096 | 13 / 28 |
| TSPulse (zero-shot) | 47 | +0.022 | -0.040 to +0.089 | 0.3308 | 14 / 26 |
| TimesFM (zero-shot, per channel, mean over channels) | 47 | +0.051 | -0.014 to +0.119 | 0.8792 | 16 / 30 |
| Chronos (zero-shot, per channel, mean over channels) | 47 | +0.057 | -0.011 to +0.127 | 0.9540 | 17 / 29 |
| Squared difference | 47 | +0.063 | -0.008 to +0.132 | 0.6332 | 16 / 30 |
| Random score | 47 | +0.077 | +0.001 to +0.155 | 0.4984 | 19 / 28 |
| Constant score | 47 | +0.083 | +0.008 to +0.161 | 0.4402 | 19 / 28 |

### Ours, single model (seed 0), frozen inference + prefix calibration + RMS over channels: paired differences on track TM

Ours minus the baseline per series; wins and losses beyond 0.01.

| Against | Series | Difference | 95% CI | p | Wins / losses |
|---|---|---|---|---|---|
| AxonAD (trained per series on the prefix, TSB-AD hyperparameters) | 47 | -0.149 | -0.239 to -0.062 | 0.0006 | 10 / 36 |
| PCA | 46 | -0.145 | -0.241 to -0.055 | 0.0024 | 12 / 33 |
| CNN (trained per series on the prefix, TSB-AD hyperparameters) | 47 | -0.066 | -0.127 to -0.001 | 0.0080 | 11 / 36 |
| LSTMAD (trained per series on the prefix, TSB-AD hyperparameters) | 47 | -0.056 | -0.129 to +0.017 | 0.0170 | 11 / 36 |
| OmniAnomaly (trained per series on the prefix, TSB-AD hyperparameters) | 47 | -0.041 | -0.118 to +0.039 | 0.0875 | 14 / 32 |
| Time-RCD (zero-shot, univariate checkpoint per channel, mean over channels) | 47 | -0.005 | -0.071 to +0.059 | 0.2809 | 13 / 26 |
| Time-RCD (zero-shot, multivariate checkpoint) | 46 | -0.003 | -0.046 to +0.044 | 0.2726 | 10 / 11 |
| Syntropic (prefix statistics + Time-RCD, per channel, mean over channels; reads the train split) | 47 | +0.015 | -0.050 to +0.080 | 0.9540 | 20 / 23 |
| MOMENT (zero-shot, per channel, mean over channels) | 47 | +0.022 | -0.040 to +0.087 | 0.2535 | 14 / 32 |
| Moving variance (96) | 47 | +0.030 | -0.036 to +0.101 | 0.6257 | 15 / 27 |
| TSPulse (zero-shot) | 47 | +0.038 | -0.023 to +0.106 | 0.4402 | 14 / 25 |
| TimesFM (zero-shot, per channel, mean over channels) | 47 | +0.067 | -0.002 to +0.138 | 0.8054 | 17 / 28 |
| Chronos (zero-shot, per channel, mean over channels) | 47 | +0.073 | +0.002 to +0.147 | 0.4402 | 18 / 28 |
| Squared difference | 47 | +0.078 | +0.003 to +0.153 | 0.3803 | 17 / 28 |
| Random score | 47 | +0.093 | +0.014 to +0.174 | 0.2762 | 19 / 28 |
| Constant score | 47 | +0.099 | +0.021 to +0.180 | 0.2715 | 19 / 27 |

### Ours, one model distilled from the four (half teachers, half labels), frozen inference settings: paired differences on track TM

Ours minus the baseline per series; wins and losses beyond 0.01.

| Against | Series | Difference | 95% CI | p | Wins / losses |
|---|---|---|---|---|---|
| AxonAD (trained per series on the prefix, TSB-AD hyperparameters) | 47 | -0.182 | -0.274 to -0.094 | 0.0002 | 10 / 36 |
| PCA | 46 | -0.178 | -0.272 to -0.088 | 0.0005 | 11 / 35 |
| CNN (trained per series on the prefix, TSB-AD hyperparameters) | 47 | -0.098 | -0.164 to -0.033 | 0.0010 | 11 / 36 |
| LSTMAD (trained per series on the prefix, TSB-AD hyperparameters) | 47 | -0.089 | -0.166 to -0.015 | 0.0033 | 11 / 36 |
| OmniAnomaly (trained per series on the prefix, TSB-AD hyperparameters) | 47 | -0.073 | -0.154 to +0.007 | 0.0229 | 13 / 33 |
| Time-RCD (zero-shot, univariate checkpoint per channel, mean over channels) | 47 | -0.037 | -0.100 to +0.026 | 0.0529 | 11 / 26 |
| Time-RCD (zero-shot, multivariate checkpoint) | 46 | -0.037 | -0.089 to +0.015 | 0.7867 | 11 / 14 |
| Syntropic (prefix statistics + Time-RCD, per channel, mean over channels; reads the train split) | 47 | -0.018 | -0.078 to +0.041 | 0.3204 | 17 / 25 |
| MOMENT (zero-shot, per channel, mean over channels) | 47 | -0.011 | -0.076 to +0.057 | 0.0798 | 11 / 33 |
| Moving variance (96) | 47 | -0.002 | -0.074 to +0.070 | 0.2715 | 14 / 27 |
| TSPulse (zero-shot) | 47 | +0.005 | -0.062 to +0.076 | 0.1824 | 13 / 27 |
| TimesFM (zero-shot, per channel, mean over channels) | 47 | +0.035 | -0.029 to +0.102 | 0.5463 | 16 / 31 |
| Chronos (zero-shot, per channel, mean over channels) | 47 | +0.040 | -0.025 to +0.109 | 0.7731 | 16 / 31 |
| Squared difference | 47 | +0.046 | -0.021 to +0.114 | 0.8544 | 15 / 31 |
| Random score | 47 | +0.060 | -0.013 to +0.137 | 0.6941 | 17 / 29 |
| Constant score | 47 | +0.067 | -0.006 to +0.144 | 0.6787 | 17 / 29 |

### Ours, one model distilled from the four (half teachers, half labels), student seed 4: paired differences on track TM

Ours minus the baseline per series; wins and losses beyond 0.01.

| Against | Series | Difference | 95% CI | p | Wins / losses |
|---|---|---|---|---|---|
| AxonAD (trained per series on the prefix, TSB-AD hyperparameters) | 47 | -0.176 | -0.266 to -0.089 | 0.0002 | 9 / 36 |
| PCA | 46 | -0.173 | -0.264 to -0.083 | 0.0007 | 11 / 34 |
| CNN (trained per series on the prefix, TSB-AD hyperparameters) | 47 | -0.092 | -0.158 to -0.027 | 0.0026 | 11 / 36 |
| LSTMAD (trained per series on the prefix, TSB-AD hyperparameters) | 47 | -0.083 | -0.157 to -0.009 | 0.0077 | 11 / 36 |
| OmniAnomaly (trained per series on the prefix, TSB-AD hyperparameters) | 47 | -0.067 | -0.147 to +0.012 | 0.0431 | 13 / 33 |
| Time-RCD (zero-shot, univariate checkpoint per channel, mean over channels) | 47 | -0.031 | -0.094 to +0.032 | 0.0644 | 11 / 28 |
| Time-RCD (zero-shot, multivariate checkpoint) | 46 | -0.031 | -0.082 to +0.020 | 0.4880 | 10 / 12 |
| Syntropic (prefix statistics + Time-RCD, per channel, mean over channels; reads the train split) | 47 | -0.012 | -0.069 to +0.046 | 0.4156 | 19 / 26 |
| MOMENT (zero-shot, per channel, mean over channels) | 47 | -0.005 | -0.068 to +0.063 | 0.1410 | 13 / 33 |
| Moving variance (96) | 47 | +0.004 | -0.066 to +0.074 | 0.3689 | 14 / 28 |
| TSPulse (zero-shot) | 47 | +0.011 | -0.056 to +0.080 | 0.3468 | 15 / 25 |
| TimesFM (zero-shot, per channel, mean over channels) | 47 | +0.041 | -0.024 to +0.107 | 0.6109 | 17 / 30 |
| Chronos (zero-shot, per channel, mean over channels) | 47 | +0.047 | -0.020 to +0.114 | 0.7811 | 17 / 30 |
| Squared difference | 47 | +0.052 | -0.015 to +0.118 | 0.8462 | 16 / 30 |
| Random score | 47 | +0.066 | -0.006 to +0.142 | 0.6710 | 19 / 28 |
| Constant score | 47 | +0.073 | +0.001 to +0.147 | 0.6407 | 19 / 28 |

### Post-evaluation variant: mean of four models, channels with fewer than 32 distinct values left out: paired differences on track TM

Ours minus the baseline per series; wins and losses beyond 0.01.

| Against | Series | Difference | 95% CI | p | Wins / losses |
|---|---|---|---|---|---|
| AxonAD (trained per series on the prefix, TSB-AD hyperparameters) | 47 | -0.181 | -0.265 to -0.099 | 0.0000 | 9 / 37 |
| PCA | 46 | -0.177 | -0.265 to -0.091 | 0.0002 | 10 / 35 |
| CNN (trained per series on the prefix, TSB-AD hyperparameters) | 47 | -0.097 | -0.154 to -0.035 | 0.0001 | 9 / 38 |
| LSTMAD (trained per series on the prefix, TSB-AD hyperparameters) | 47 | -0.087 | -0.155 to -0.016 | 0.0004 | 9 / 38 |
| OmniAnomaly (trained per series on the prefix, TSB-AD hyperparameters) | 47 | -0.072 | -0.145 to +0.002 | 0.0121 | 13 / 32 |
| Time-RCD (zero-shot, univariate checkpoint per channel, mean over channels) | 47 | -0.036 | -0.095 to +0.022 | 0.0570 | 12 / 26 |
| Time-RCD (zero-shot, multivariate checkpoint) | 46 | -0.035 | -0.082 to +0.011 | 0.9827 | 8 / 14 |
| Syntropic (prefix statistics + Time-RCD, per channel, mean over channels; reads the train split) | 47 | -0.016 | -0.075 to +0.045 | 0.3052 | 17 / 27 |
| MOMENT (zero-shot, per channel, mean over channels) | 47 | -0.009 | -0.065 to +0.054 | 0.0442 | 12 / 34 |
| Moving variance (96) | 47 | -0.001 | -0.064 to +0.066 | 0.2363 | 13 / 29 |
| TSPulse (zero-shot) | 47 | +0.007 | -0.052 to +0.071 | 0.1591 | 14 / 26 |
| TimesFM (zero-shot, per channel, mean over channels) | 47 | +0.036 | -0.025 to +0.099 | 0.6864 | 16 / 30 |
| Chronos (zero-shot, per channel, mean over channels) | 47 | +0.042 | -0.023 to +0.107 | 0.8875 | 17 / 29 |
| Squared difference | 47 | +0.047 | -0.019 to +0.114 | 0.6482 | 16 / 30 |
| Random score | 47 | +0.062 | -0.009 to +0.133 | 0.4984 | 19 / 28 |
| Constant score | 47 | +0.068 | -0.002 to +0.137 | 0.4402 | 19 / 28 |

### Post-evaluation variant: single model (seed 0), channels with fewer than 32 distinct values left out: paired differences on track TM

Ours minus the baseline per series; wins and losses beyond 0.01.

| Against | Series | Difference | 95% CI | p | Wins / losses |
|---|---|---|---|---|---|
| AxonAD (trained per series on the prefix, TSB-AD hyperparameters) | 47 | -0.165 | -0.250 to -0.081 | 0.0001 | 9 / 36 |
| PCA | 46 | -0.161 | -0.251 to -0.074 | 0.0003 | 11 / 34 |
| CNN (trained per series on the prefix, TSB-AD hyperparameters) | 47 | -0.082 | -0.137 to -0.019 | 0.0004 | 9 / 38 |
| LSTMAD (trained per series on the prefix, TSB-AD hyperparameters) | 47 | -0.072 | -0.142 to +0.002 | 0.0009 | 9 / 38 |
| OmniAnomaly (trained per series on the prefix, TSB-AD hyperparameters) | 47 | -0.056 | -0.130 to +0.018 | 0.0192 | 14 / 32 |
| Time-RCD (zero-shot, univariate checkpoint per channel, mean over channels) | 47 | -0.020 | -0.080 to +0.038 | 0.1755 | 13 / 25 |
| Time-RCD (zero-shot, multivariate checkpoint) | 46 | -0.019 | -0.060 to +0.025 | 0.5733 | 9 / 12 |
| Syntropic (prefix statistics + Time-RCD, per channel, mean over channels; reads the train split) | 47 | -0.001 | -0.066 to +0.065 | 0.6558 | 19 / 24 |
| MOMENT (zero-shot, per channel, mean over channels) | 47 | +0.006 | -0.051 to +0.069 | 0.0516 | 11 / 34 |
| Moving variance (96) | 47 | +0.015 | -0.048 to +0.082 | 0.3523 | 14 / 28 |
| TSPulse (zero-shot) | 47 | +0.022 | -0.036 to +0.087 | 0.1824 | 14 / 26 |
| TimesFM (zero-shot, per channel, mean over channels) | 47 | +0.052 | -0.015 to +0.120 | 0.9958 | 17 / 28 |
| Chronos (zero-shot, per channel, mean over channels) | 47 | +0.057 | -0.012 to +0.127 | 0.6332 | 18 / 27 |
| Squared difference | 47 | +0.063 | -0.010 to +0.134 | 0.4984 | 18 / 28 |
| Random score | 47 | +0.077 | +0.002 to +0.154 | 0.2762 | 19 / 28 |
| Constant score | 47 | +0.084 | +0.009 to +0.159 | 0.2670 | 19 / 27 |

### Post-evaluation variant: one model distilled from the four, channels with fewer than 32 distinct values left out: paired differences on track TM

Ours minus the baseline per series; wins and losses beyond 0.01.

| Against | Series | Difference | 95% CI | p | Wins / losses |
|---|---|---|---|---|---|
| AxonAD (trained per series on the prefix, TSB-AD hyperparameters) | 47 | -0.196 | -0.283 to -0.113 | 0.0000 | 10 / 36 |
| PCA | 46 | -0.192 | -0.282 to -0.107 | 0.0001 | 11 / 35 |
| CNN (trained per series on the prefix, TSB-AD hyperparameters) | 47 | -0.112 | -0.173 to -0.050 | 0.0001 | 7 / 38 |
| LSTMAD (trained per series on the prefix, TSB-AD hyperparameters) | 47 | -0.102 | -0.176 to -0.029 | 0.0002 | 8 / 38 |
| OmniAnomaly (trained per series on the prefix, TSB-AD hyperparameters) | 47 | -0.087 | -0.163 to -0.012 | 0.0072 | 13 / 33 |
| Time-RCD (zero-shot, univariate checkpoint per channel, mean over channels) | 47 | -0.051 | -0.108 to +0.007 | 0.0257 | 11 / 26 |
| Time-RCD (zero-shot, multivariate checkpoint) | 46 | -0.050 | -0.100 to -0.002 | 0.8626 | 10 / 15 |
| Syntropic (prefix statistics + Time-RCD, per channel, mean over channels; reads the train split) | 47 | -0.031 | -0.090 to +0.027 | 0.1167 | 15 / 26 |
| MOMENT (zero-shot, per channel, mean over channels) | 47 | -0.024 | -0.086 to +0.040 | 0.0312 | 10 / 35 |
| Moving variance (96) | 47 | -0.016 | -0.082 to +0.052 | 0.1468 | 13 / 28 |
| TSPulse (zero-shot) | 47 | -0.009 | -0.073 to +0.058 | 0.1002 | 12 / 28 |
| TimesFM (zero-shot, per channel, mean over channels) | 47 | +0.021 | -0.039 to +0.084 | 0.5118 | 15 / 32 |
| Chronos (zero-shot, per channel, mean over channels) | 47 | +0.027 | -0.034 to +0.091 | 0.7491 | 15 / 32 |
| Squared difference | 47 | +0.032 | -0.030 to +0.096 | 0.9624 | 15 / 31 |
| Random score | 47 | +0.047 | -0.020 to +0.115 | 0.7019 | 17 / 29 |
| Constant score | 47 | +0.053 | -0.014 to +0.121 | 0.6787 | 17 / 29 |

### Post-evaluation variant: one model distilled from the four (student seed 4), channels with fewer than 32 distinct values left out: paired differences on track TM

Ours minus the baseline per series; wins and losses beyond 0.01.

| Against | Series | Difference | 95% CI | p | Wins / losses |
|---|---|---|---|---|---|
| AxonAD (trained per series on the prefix, TSB-AD hyperparameters) | 47 | -0.192 | -0.276 to -0.110 | 0.0000 | 9 / 37 |
| PCA | 46 | -0.189 | -0.277 to -0.106 | 0.0001 | 10 / 34 |
| CNN (trained per series on the prefix, TSB-AD hyperparameters) | 47 | -0.108 | -0.169 to -0.044 | 0.0001 | 9 / 38 |
| LSTMAD (trained per series on the prefix, TSB-AD hyperparameters) | 47 | -0.099 | -0.170 to -0.027 | 0.0003 | 9 / 38 |
| OmniAnomaly (trained per series on the prefix, TSB-AD hyperparameters) | 47 | -0.083 | -0.158 to -0.011 | 0.0077 | 13 / 33 |
| Time-RCD (zero-shot, multivariate checkpoint) | 46 | -0.047 | -0.095 to +0.001 | 0.8796 | 9 / 14 |
| Time-RCD (zero-shot, univariate checkpoint per channel, mean over channels) | 47 | -0.047 | -0.105 to +0.011 | 0.0312 | 11 / 27 |
| Syntropic (prefix statistics + Time-RCD, per channel, mean over channels; reads the train split) | 47 | -0.028 | -0.085 to +0.030 | 0.1353 | 17 / 28 |
| MOMENT (zero-shot, per channel, mean over channels) | 47 | -0.021 | -0.081 to +0.042 | 0.0287 | 12 / 33 |
| Moving variance (96) | 47 | -0.012 | -0.076 to +0.054 | 0.1688 | 13 / 28 |
| TSPulse (zero-shot) | 47 | -0.005 | -0.068 to +0.061 | 0.1410 | 14 / 26 |
| TimesFM (zero-shot, per channel, mean over channels) | 47 | +0.025 | -0.035 to +0.085 | 0.5603 | 16 / 31 |
| Chronos (zero-shot, per channel, mean over channels) | 47 | +0.031 | -0.030 to +0.093 | 0.7491 | 16 / 31 |
| Squared difference | 47 | +0.036 | -0.027 to +0.100 | 0.9207 | 16 / 30 |
| Random score | 47 | +0.050 | -0.017 to +0.119 | 0.6787 | 19 / 28 |
| Constant score | 47 | +0.057 | -0.010 to +0.124 | 0.6482 | 19 / 28 |

### Post-hoc variant: mean of four models + operating-point alignment: paired differences on track TM

Ours minus the baseline per series; wins and losses beyond 0.01.

| Against | Series | Difference | 95% CI | p | Wins / losses |
|---|---|---|---|---|---|
| AxonAD (trained per series on the prefix, TSB-AD hyperparameters) | 47 | -0.159 | -0.248 to -0.073 | 0.0004 | 10 / 37 |
| PCA | 46 | -0.155 | -0.249 to -0.065 | 0.0015 | 10 / 34 |
| CNN (trained per series on the prefix, TSB-AD hyperparameters) | 47 | -0.075 | -0.136 to -0.011 | 0.0107 | 11 / 36 |
| LSTMAD (trained per series on the prefix, TSB-AD hyperparameters) | 47 | -0.066 | -0.138 to +0.007 | 0.0160 | 11 / 36 |
| OmniAnomaly (trained per series on the prefix, TSB-AD hyperparameters) | 47 | -0.050 | -0.129 to +0.029 | 0.0570 | 13 / 32 |
| Time-RCD (zero-shot, univariate checkpoint per channel, mean over channels) | 47 | -0.014 | -0.079 to +0.047 | 0.1560 | 13 / 27 |
| Time-RCD (zero-shot, multivariate checkpoint) | 46 | -0.013 | -0.062 to +0.038 | 0.3233 | 11 / 12 |
| Syntropic (prefix statistics + Time-RCD, per channel, mean over channels; reads the train split) | 47 | +0.005 | -0.057 to +0.070 | 0.7019 | 18 / 25 |
| MOMENT (zero-shot, per channel, mean over channels) | 47 | +0.012 | -0.048 to +0.077 | 0.1824 | 12 / 33 |
| Moving variance (96) | 47 | +0.021 | -0.047 to +0.091 | 0.4528 | 13 / 28 |
| TSPulse (zero-shot) | 47 | +0.028 | -0.034 to +0.095 | 0.3633 | 14 / 26 |
| TimesFM (zero-shot, per channel, mean over channels) | 47 | +0.058 | -0.008 to +0.126 | 0.8462 | 17 / 30 |
| Chronos (zero-shot, per channel, mean over channels) | 47 | +0.064 | -0.006 to +0.136 | 0.7254 | 17 / 30 |
| Squared difference | 47 | +0.069 | -0.003 to +0.143 | 0.6109 | 16 / 30 |
| Random score | 47 | +0.084 | +0.006 to +0.164 | 0.4917 | 18 / 28 |
| Constant score | 47 | +0.090 | +0.012 to +0.170 | 0.4402 | 18 / 28 |

### Post-hoc variant: single model (seed 0) + operating-point alignment: paired differences on track TM

Ours minus the baseline per series; wins and losses beyond 0.01.

| Against | Series | Difference | 95% CI | p | Wins / losses |
|---|---|---|---|---|---|
| AxonAD (trained per series on the prefix, TSB-AD hyperparameters) | 47 | -0.143 | -0.232 to -0.056 | 0.0008 | 10 / 36 |
| PCA | 46 | -0.138 | -0.232 to -0.047 | 0.0028 | 12 / 33 |
| CNN (trained per series on the prefix, TSB-AD hyperparameters) | 47 | -0.059 | -0.119 to +0.006 | 0.0156 | 11 / 36 |
| LSTMAD (trained per series on the prefix, TSB-AD hyperparameters) | 47 | -0.049 | -0.122 to +0.023 | 0.0236 | 11 / 36 |
| OmniAnomaly (trained per series on the prefix, TSB-AD hyperparameters) | 47 | -0.034 | -0.111 to +0.046 | 0.1094 | 14 / 32 |
| Time-RCD (zero-shot, univariate checkpoint per channel, mean over channels) | 47 | +0.002 | -0.062 to +0.065 | 0.3308 | 13 / 25 |
| Time-RCD (zero-shot, multivariate checkpoint) | 46 | +0.003 | -0.040 to +0.052 | 0.2151 | 12 / 11 |
| Syntropic (prefix statistics + Time-RCD, per channel, mean over channels; reads the train split) | 47 | +0.022 | -0.044 to +0.090 | 0.8875 | 21 / 23 |
| MOMENT (zero-shot, per channel, mean over channels) | 47 | +0.029 | -0.031 to +0.094 | 0.2953 | 14 / 32 |
| Moving variance (96) | 47 | +0.037 | -0.029 to +0.108 | 0.7175 | 15 / 26 |
| TSPulse (zero-shot) | 47 | +0.045 | -0.016 to +0.113 | 0.4851 | 14 / 25 |
| TimesFM (zero-shot, per channel, mean over channels) | 47 | +0.074 | +0.005 to +0.146 | 0.5533 | 18 / 27 |
| Chronos (zero-shot, per channel, mean over channels) | 47 | +0.080 | +0.008 to +0.155 | 0.4278 | 18 / 27 |
| Squared difference | 47 | +0.085 | +0.009 to +0.162 | 0.3689 | 17 / 27 |
| Random score | 47 | +0.100 | +0.020 to +0.182 | 0.2715 | 19 / 28 |
| Constant score | 47 | +0.106 | +0.026 to +0.188 | 0.2670 | 19 / 26 |

### Post-hoc variant: one model distilled from the four + operating-point alignment: paired differences on track TM

Ours minus the baseline per series; wins and losses beyond 0.01.

| Against | Series | Difference | 95% CI | p | Wins / losses |
|---|---|---|---|---|---|
| AxonAD (trained per series on the prefix, TSB-AD hyperparameters) | 47 | -0.176 | -0.266 to -0.088 | 0.0002 | 10 / 36 |
| PCA | 46 | -0.172 | -0.265 to -0.084 | 0.0005 | 11 / 35 |
| CNN (trained per series on the prefix, TSB-AD hyperparameters) | 47 | -0.092 | -0.157 to -0.029 | 0.0016 | 11 / 36 |
| LSTMAD (trained per series on the prefix, TSB-AD hyperparameters) | 47 | -0.083 | -0.158 to -0.010 | 0.0051 | 11 / 36 |
| OmniAnomaly (trained per series on the prefix, TSB-AD hyperparameters) | 47 | -0.067 | -0.146 to +0.012 | 0.0304 | 13 / 33 |
| Time-RCD (zero-shot, univariate checkpoint per channel, mean over channels) | 47 | -0.031 | -0.092 to +0.031 | 0.0599 | 11 / 26 |
| Time-RCD (zero-shot, multivariate checkpoint) | 46 | -0.030 | -0.081 to +0.020 | 0.7454 | 10 / 14 |
| Syntropic (prefix statistics + Time-RCD, per channel, mean over channels; reads the train split) | 47 | -0.012 | -0.072 to +0.047 | 0.4278 | 17 / 25 |
| MOMENT (zero-shot, per channel, mean over channels) | 47 | -0.005 | -0.069 to +0.064 | 0.0875 | 11 / 33 |
| Moving variance (96) | 47 | +0.004 | -0.068 to +0.076 | 0.3002 | 14 / 27 |
| TSPulse (zero-shot) | 47 | +0.011 | -0.055 to +0.081 | 0.1859 | 13 / 27 |
| TimesFM (zero-shot, per channel, mean over channels) | 47 | +0.041 | -0.023 to +0.109 | 0.5818 | 16 / 31 |
| Chronos (zero-shot, per channel, mean over channels) | 47 | +0.047 | -0.018 to +0.115 | 0.7973 | 16 / 31 |
| Squared difference | 47 | +0.052 | -0.015 to +0.120 | 0.8217 | 15 / 30 |
| Random score | 47 | +0.067 | -0.006 to +0.144 | 0.5674 | 18 / 29 |
| Constant score | 47 | +0.073 | -0.000 to +0.150 | 0.4786 | 18 / 29 |

### Post-hoc variant: one model distilled from the four (student seed 4) + operating-point alignment: paired differences on track TM

Ours minus the baseline per series; wins and losses beyond 0.01.

| Against | Series | Difference | 95% CI | p | Wins / losses |
|---|---|---|---|---|---|
| AxonAD (trained per series on the prefix, TSB-AD hyperparameters) | 47 | -0.169 | -0.257 to -0.083 | 0.0002 | 9 / 36 |
| PCA | 46 | -0.165 | -0.256 to -0.077 | 0.0009 | 11 / 34 |
| CNN (trained per series on the prefix, TSB-AD hyperparameters) | 47 | -0.085 | -0.149 to -0.021 | 0.0057 | 11 / 36 |
| LSTMAD (trained per series on the prefix, TSB-AD hyperparameters) | 47 | -0.075 | -0.147 to -0.004 | 0.0103 | 11 / 36 |
| OmniAnomaly (trained per series on the prefix, TSB-AD hyperparameters) | 47 | -0.060 | -0.138 to +0.018 | 0.0542 | 13 / 33 |
| Time-RCD (zero-shot, univariate checkpoint per channel, mean over channels) | 47 | -0.024 | -0.086 to +0.039 | 0.1271 | 12 / 26 |
| Time-RCD (zero-shot, multivariate checkpoint) | 46 | -0.023 | -0.074 to +0.028 | 0.2973 | 13 / 11 |
| Syntropic (prefix statistics + Time-RCD, per channel, mean over channels; reads the train split) | 47 | -0.004 | -0.061 to +0.053 | 0.5463 | 19 / 26 |
| MOMENT (zero-shot, per channel, mean over channels) | 47 | +0.003 | -0.061 to +0.069 | 0.2199 | 14 / 32 |
| Moving variance (96) | 47 | +0.011 | -0.060 to +0.082 | 0.4786 | 15 / 27 |
| TSPulse (zero-shot) | 47 | +0.019 | -0.049 to +0.087 | 0.4656 | 15 / 25 |
| TimesFM (zero-shot, per channel, mean over channels) | 47 | +0.048 | -0.016 to +0.114 | 0.9041 | 17 / 30 |
| Chronos (zero-shot, per channel, mean over channels) | 47 | +0.054 | -0.013 to +0.122 | 0.9290 | 17 / 30 |
| Squared difference | 47 | +0.059 | -0.009 to +0.127 | 0.6036 | 17 / 29 |
| Random score | 47 | +0.074 | -0.000 to +0.149 | 0.3204 | 19 / 28 |
| Constant score | 47 | +0.080 | +0.007 to +0.155 | 0.2905 | 19 / 28 |

### Post-hoc variant: mean of four models, prefix and later data scored apart + alignment: paired differences on track TM

Ours minus the baseline per series; wins and losses beyond 0.01.

| Against | Series | Difference | 95% CI | p | Wins / losses |
|---|---|---|---|---|---|
| AxonAD (trained per series on the prefix, TSB-AD hyperparameters) | 47 | -0.020 | -0.100 to +0.053 | 0.4465 | 18 / 24 |
| PCA | 46 | -0.013 | -0.089 to +0.066 | 0.4287 | 19 / 25 |
| CNN (trained per series on the prefix, TSB-AD hyperparameters) | 47 | +0.063 | +0.007 to +0.120 | 0.0836 | 26 / 20 |
| LSTMAD (trained per series on the prefix, TSB-AD hyperparameters) | 47 | +0.073 | +0.012 to +0.135 | 0.1142 | 23 / 18 |
| OmniAnomaly (trained per series on the prefix, TSB-AD hyperparameters) | 47 | +0.088 | +0.022 to +0.155 | 0.1118 | 26 / 20 |
| Time-RCD (zero-shot, univariate checkpoint per channel, mean over channels) | 47 | +0.124 | +0.063 to +0.183 | 0.0002 | 31 / 9 |
| Time-RCD (zero-shot, multivariate checkpoint) | 46 | +0.128 | +0.081 to +0.181 | 0.0000 | 36 / 6 |
| Syntropic (prefix statistics + Time-RCD, per channel, mean over channels; reads the train split) | 47 | +0.144 | +0.076 to +0.213 | 0.0004 | 33 / 14 |
| MOMENT (zero-shot, per channel, mean over channels) | 47 | +0.151 | +0.090 to +0.213 | 0.0000 | 31 / 11 |
| Moving variance (96) | 47 | +0.159 | +0.096 to +0.224 | 0.0000 | 33 / 11 |
| TSPulse (zero-shot) | 47 | +0.167 | +0.102 to +0.232 | 0.0000 | 33 / 8 |
| TimesFM (zero-shot, per channel, mean over channels) | 47 | +0.196 | +0.127 to +0.269 | 0.0000 | 33 / 12 |
| Chronos (zero-shot, per channel, mean over channels) | 47 | +0.202 | +0.131 to +0.277 | 0.0000 | 31 / 11 |
| Squared difference | 47 | +0.207 | +0.136 to +0.286 | 0.0000 | 32 / 12 |
| Random score | 47 | +0.222 | +0.144 to +0.303 | 0.0000 | 33 / 13 |
| Constant score | 47 | +0.228 | +0.151 to +0.310 | 0.0000 | 33 / 10 |

### Post-hoc variant: single model, prefix and later data scored apart + alignment: paired differences on track TM

Ours minus the baseline per series; wins and losses beyond 0.01.

| Against | Series | Difference | 95% CI | p | Wins / losses |
|---|---|---|---|---|---|
| AxonAD (trained per series on the prefix, TSB-AD hyperparameters) | 47 | -0.071 | -0.158 to +0.011 | 0.0490 | 16 / 28 |
| PCA | 46 | -0.065 | -0.153 to +0.022 | 0.0884 | 15 / 28 |
| CNN (trained per series on the prefix, TSB-AD hyperparameters) | 47 | +0.012 | -0.048 to +0.074 | 0.5393 | 18 / 28 |
| LSTMAD (trained per series on the prefix, TSB-AD hyperparameters) | 47 | +0.022 | -0.045 to +0.089 | 0.7019 | 20 / 26 |
| OmniAnomaly (trained per series on the prefix, TSB-AD hyperparameters) | 47 | +0.037 | -0.037 to +0.112 | 0.9875 | 19 / 25 |
| Time-RCD (zero-shot, univariate checkpoint per channel, mean over channels) | 47 | +0.074 | +0.010 to +0.137 | 0.0216 | 31 / 15 |
| Time-RCD (zero-shot, multivariate checkpoint) | 46 | +0.076 | +0.027 to +0.126 | 0.0001 | 36 / 7 |
| Syntropic (prefix statistics + Time-RCD, per channel, mean over channels; reads the train split) | 47 | +0.093 | +0.025 to +0.160 | 0.0118 | 30 / 14 |
| MOMENT (zero-shot, per channel, mean over channels) | 47 | +0.100 | +0.038 to +0.166 | 0.0017 | 30 / 13 |
| Moving variance (96) | 47 | +0.109 | +0.041 to +0.177 | 0.0013 | 31 / 13 |
| TSPulse (zero-shot) | 47 | +0.116 | +0.051 to +0.185 | 0.0008 | 28 / 11 |
| TimesFM (zero-shot, per channel, mean over channels) | 47 | +0.146 | +0.077 to +0.216 | 0.0032 | 26 / 20 |
| Chronos (zero-shot, per channel, mean over channels) | 47 | +0.151 | +0.079 to +0.225 | 0.0046 | 25 / 19 |
| Squared difference | 47 | +0.157 | +0.082 to +0.233 | 0.0067 | 25 / 19 |
| Random score | 47 | +0.171 | +0.091 to +0.253 | 0.0046 | 26 / 19 |
| Constant score | 47 | +0.177 | +0.097 to +0.258 | 0.0027 | 26 / 20 |

