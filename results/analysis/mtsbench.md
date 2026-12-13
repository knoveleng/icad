<!-- Rendered from mtsbench.json; regenerate, do not edit. -->

# mTSBench: ours against the published per-series results

Mean VUS-PR on the test split of the 344 series (fixed window 100), and the mean of the 19 per-dataset means. Published numbers are the authors' own, with default settings for every detector.

| Method | Mean over series | 95% CI | Mean over datasets |
|---|---|---|---|
| Post-hoc variant: mean of four models, prefix and later data scored apart + alignment | 0.522 | 0.489–0.555 | 0.509 |
| Post-evaluation variant: mean of four models, channels with fewer than 32 distinct values left out | 0.514 | 0.483–0.547 | 0.498 |
| Post-evaluation variant: one model distilled from the four (student seed 4), channels with fewer than 32 distinct values left out | 0.511 | 0.480–0.545 | 0.503 |
| Post-evaluation variant: one model distilled from the four, channels with fewer than 32 distinct values left out | 0.508 | 0.478–0.542 | 0.501 |
| Ours, mean of four models, frozen inference + prefix calibration + RMS over channels | 0.508 | 0.478–0.541 | 0.495 |
| Ours, one model distilled from the four (half teachers, half labels), student seed 4 | 0.504 | 0.474–0.538 | 0.501 |
| Ours, one model distilled from the four (half teachers, half labels), frozen inference settings | 0.502 | 0.472–0.535 | 0.499 |
| Post-hoc variant: single model, prefix and later data scored apart + alignment | 0.499 | 0.468–0.532 | 0.487 |
| Post-evaluation variant: single model (seed 0), channels with fewer than 32 distinct values left out | 0.495 | 0.464–0.528 | 0.478 |
| Ours, single model (seed 0), frozen inference + prefix calibration + RMS over channels | 0.490 | 0.459–0.522 | 0.475 |
| PCA | 0.348 |  | 0.329 |
| OmniAnomaly | 0.347 |  | 0.328 |
| OFA | 0.322 |  | 0.313 |
| CNN | 0.291 |  | 0.321 |
| IForest | 0.283 |  | 0.300 |
| ALLM4TS | 0.278 |  | 0.262 |
| LSTMAD | 0.267 |  | 0.315 |
| KMeansAD | 0.264 |  | 0.299 |
| TranAD | 0.252 |  | 0.292 |
| USAD | 0.249 |  | 0.289 |
| MCD | 0.236 |  | 0.292 |
| AutoEncoder | 0.232 |  | 0.250 |
| TimesNet | 0.232 |  | 0.262 |
| Donut | 0.228 |  | 0.265 |
| FITS | 0.221 |  | 0.249 |
| OCSVM | 0.216 |  | 0.264 |
| CBLOF | 0.208 |  | 0.254 |
| EIF | 0.206 |  | 0.251 |
| RobustPCA | 0.197 |  | 0.236 |
| COPOD | 0.190 |  | 0.248 |
| HBOS | 0.189 |  | 0.239 |
| KNN | 0.188 |  | 0.228 |
| LOF | 0.173 |  | 0.198 |
| AnomalyTransformer | 0.153 |  | 0.174 |
| *Per-series best of the 24 published detectors (oracle)* | 0.524 | | 0.549 |

## Ours, mean of four models, frozen inference + prefix calibration + RMS over channels: paired differences

Ours minus theirs per series; 95% bootstrap interval; Wilcoxon signed-rank p; wins and losses beyond 0.01.

| Against | Difference | 95% CI | p | Wins / losses |
|---|---|---|---|---|
| PCA | +0.160 | +0.132 to +0.191 | 0.0000 | 225 / 86 |
| OmniAnomaly | +0.161 | +0.132 to +0.191 | 0.0000 | 227 / 85 |
| OFA | +0.186 | +0.156 to +0.216 | 0.0000 | 241 / 76 |
| CNN | +0.217 | +0.190 to +0.245 | 0.0000 | 279 / 43 |
| IForest | +0.225 | +0.197 to +0.255 | 0.0000 | 273 / 53 |

## Ours, mean of four models, frozen inference + prefix calibration + RMS over channels: by dataset

Rank is our place among the 24 published detectors' dataset means (1 = above all of them).

| Dataset | Series | Ours | PCA | Best published on this dataset | Rank of ours (of 25) |
|---|---|---|---|---|---|
| SVDB | 78 | 0.471 | 0.437 | 0.445 (OFA) | 1 |
| SMAP | 48 | 0.659 | 0.306 | 0.387 (IForest) | 1 |
| MITDB | 47 | 0.438 | 0.230 | 0.288 (CNN) | 1 |
| GutenTAG | 30 | 0.676 | 0.469 | 0.470 (OmniAnomaly) | 1 |
| Exathlon | 30 | 0.650 | 0.512 | 0.512 (PCA) | 1 |
| MSL | 26 | 0.643 | 0.354 | 0.431 (IForest) | 1 |
| Daphnet | 26 | 0.242 | 0.283 | 0.378 (KMeansAD) | 20 |
| SMD | 18 | 0.534 | 0.450 | 0.486 (KMeansAD) | 1 |
| GHL | 14 | 0.165 | 0.033 | 0.277 (OCSVM) | 3 |
| OPPORTUNITY | 13 | 0.315 | 0.051 | 0.578 (MCD) | 2 |
| cicids | 5 | 0.433 | 0.280 | 0.388 (OCSVM) | 1 |
| room-occupancy | 2 | 0.668 | 0.623 | 0.815 (OCSVM) | 8 |
| creditcard | 1 | 0.199 | 0.117 | 0.132 (USAD) | 1 |
| PSM | 1 | 0.716 | 0.555 | 0.776 (CNN) | 2 |
| GECCO | 1 | 0.481 | 0.177 | 0.446 (LSTMAD) | 1 |
| CalIt2 | 1 | 0.242 | 0.414 | 0.595 (USAD) | 17 |
| metro | 1 | 0.053 | 0.059 | 0.086 (TranAD) | 9 |
| swan | 1 | 0.889 | 0.887 | 0.897 (OFA) | 3 |
| Genesis | 1 | 0.923 | 0.007 | 0.737 (KMeansAD) | 1 |

## Ours, single model (seed 0), frozen inference + prefix calibration + RMS over channels: paired differences

Ours minus theirs per series; 95% bootstrap interval; Wilcoxon signed-rank p; wins and losses beyond 0.01.

| Against | Difference | 95% CI | p | Wins / losses |
|---|---|---|---|---|
| PCA | +0.143 | +0.114 to +0.171 | 0.0000 | 217 / 96 |
| OmniAnomaly | +0.143 | +0.115 to +0.171 | 0.0000 | 218 / 93 |
| OFA | +0.168 | +0.139 to +0.197 | 0.0000 | 231 / 87 |
| CNN | +0.199 | +0.174 to +0.226 | 0.0000 | 276 / 46 |
| IForest | +0.207 | +0.178 to +0.238 | 0.0000 | 264 / 61 |

## Ours, single model (seed 0), frozen inference + prefix calibration + RMS over channels: by dataset

Rank is our place among the 24 published detectors' dataset means (1 = above all of them).

| Dataset | Series | Ours | PCA | Best published on this dataset | Rank of ours (of 25) |
|---|---|---|---|---|---|
| SVDB | 78 | 0.458 | 0.437 | 0.445 (OFA) | 1 |
| SMAP | 48 | 0.654 | 0.306 | 0.387 (IForest) | 1 |
| MITDB | 47 | 0.409 | 0.230 | 0.288 (CNN) | 1 |
| GutenTAG | 30 | 0.688 | 0.469 | 0.470 (OmniAnomaly) | 1 |
| Exathlon | 30 | 0.646 | 0.512 | 0.512 (PCA) | 1 |
| MSL | 26 | 0.591 | 0.354 | 0.431 (IForest) | 1 |
| Daphnet | 26 | 0.259 | 0.283 | 0.378 (KMeansAD) | 17 |
| SMD | 18 | 0.538 | 0.450 | 0.486 (KMeansAD) | 1 |
| GHL | 14 | 0.144 | 0.033 | 0.277 (OCSVM) | 3 |
| OPPORTUNITY | 13 | 0.128 | 0.051 | 0.578 (MCD) | 6 |
| cicids | 5 | 0.421 | 0.280 | 0.388 (OCSVM) | 1 |
| room-occupancy | 2 | 0.629 | 0.623 | 0.815 (OCSVM) | 10 |
| creditcard | 1 | 0.197 | 0.117 | 0.132 (USAD) | 1 |
| PSM | 1 | 0.686 | 0.555 | 0.776 (CNN) | 2 |
| GECCO | 1 | 0.490 | 0.177 | 0.446 (LSTMAD) | 1 |
| CalIt2 | 1 | 0.219 | 0.414 | 0.595 (USAD) | 18 |
| metro | 1 | 0.054 | 0.059 | 0.086 (TranAD) | 8 |
| swan | 1 | 0.894 | 0.887 | 0.897 (OFA) | 2 |
| Genesis | 1 | 0.922 | 0.007 | 0.737 (KMeansAD) | 1 |

## Post-evaluation variant: mean of four models, channels with fewer than 32 distinct values left out: paired differences

Ours minus theirs per series; 95% bootstrap interval; Wilcoxon signed-rank p; wins and losses beyond 0.01.

| Against | Difference | 95% CI | p | Wins / losses |
|---|---|---|---|---|
| PCA | +0.166 | +0.137 to +0.197 | 0.0000 | 225 / 87 |
| OmniAnomaly | +0.167 | +0.138 to +0.197 | 0.0000 | 227 / 85 |
| OFA | +0.192 | +0.161 to +0.222 | 0.0000 | 240 / 78 |
| CNN | +0.223 | +0.196 to +0.251 | 0.0000 | 279 / 41 |
| IForest | +0.231 | +0.202 to +0.261 | 0.0000 | 271 / 56 |

## Post-evaluation variant: mean of four models, channels with fewer than 32 distinct values left out: by dataset

Rank is our place among the 24 published detectors' dataset means (1 = above all of them).

| Dataset | Series | Ours | PCA | Best published on this dataset | Rank of ours (of 25) |
|---|---|---|---|---|---|
| SVDB | 78 | 0.471 | 0.437 | 0.445 (OFA) | 1 |
| SMAP | 48 | 0.659 | 0.306 | 0.387 (IForest) | 1 |
| MITDB | 47 | 0.438 | 0.230 | 0.288 (CNN) | 1 |
| GutenTAG | 30 | 0.711 | 0.469 | 0.470 (OmniAnomaly) | 1 |
| Exathlon | 30 | 0.666 | 0.512 | 0.512 (PCA) | 1 |
| MSL | 26 | 0.643 | 0.354 | 0.431 (IForest) | 1 |
| Daphnet | 26 | 0.242 | 0.283 | 0.378 (KMeansAD) | 20 |
| SMD | 18 | 0.515 | 0.450 | 0.486 (KMeansAD) | 1 |
| GHL | 14 | 0.223 | 0.033 | 0.277 (OCSVM) | 2 |
| OPPORTUNITY | 13 | 0.315 | 0.051 | 0.578 (MCD) | 2 |
| cicids | 5 | 0.436 | 0.280 | 0.388 (OCSVM) | 1 |
| room-occupancy | 2 | 0.668 | 0.623 | 0.815 (OCSVM) | 8 |
| creditcard | 1 | 0.199 | 0.117 | 0.132 (USAD) | 1 |
| PSM | 1 | 0.716 | 0.555 | 0.776 (CNN) | 2 |
| GECCO | 1 | 0.481 | 0.177 | 0.446 (LSTMAD) | 1 |
| CalIt2 | 1 | 0.242 | 0.414 | 0.595 (USAD) | 17 |
| metro | 1 | 0.053 | 0.059 | 0.086 (TranAD) | 9 |
| swan | 1 | 0.845 | 0.887 | 0.897 (OFA) | 7 |
| Genesis | 1 | 0.936 | 0.007 | 0.737 (KMeansAD) | 1 |

## Post-evaluation variant: single model (seed 0), channels with fewer than 32 distinct values left out: paired differences

Ours minus theirs per series; 95% bootstrap interval; Wilcoxon signed-rank p; wins and losses beyond 0.01.

| Against | Difference | 95% CI | p | Wins / losses |
|---|---|---|---|---|
| PCA | +0.148 | +0.120 to +0.177 | 0.0000 | 218 / 97 |
| OmniAnomaly | +0.148 | +0.120 to +0.177 | 0.0000 | 219 / 94 |
| OFA | +0.173 | +0.143 to +0.202 | 0.0000 | 229 / 90 |
| CNN | +0.204 | +0.178 to +0.230 | 0.0000 | 277 / 44 |
| IForest | +0.212 | +0.183 to +0.243 | 0.0000 | 260 / 63 |

## Post-evaluation variant: single model (seed 0), channels with fewer than 32 distinct values left out: by dataset

Rank is our place among the 24 published detectors' dataset means (1 = above all of them).

| Dataset | Series | Ours | PCA | Best published on this dataset | Rank of ours (of 25) |
|---|---|---|---|---|---|
| SVDB | 78 | 0.458 | 0.437 | 0.445 (OFA) | 1 |
| SMAP | 48 | 0.654 | 0.306 | 0.387 (IForest) | 1 |
| MITDB | 47 | 0.409 | 0.230 | 0.288 (CNN) | 1 |
| GutenTAG | 30 | 0.720 | 0.469 | 0.470 (OmniAnomaly) | 1 |
| Exathlon | 30 | 0.659 | 0.512 | 0.512 (PCA) | 1 |
| MSL | 26 | 0.591 | 0.354 | 0.431 (IForest) | 1 |
| Daphnet | 26 | 0.259 | 0.283 | 0.378 (KMeansAD) | 17 |
| SMD | 18 | 0.521 | 0.450 | 0.486 (KMeansAD) | 1 |
| GHL | 14 | 0.192 | 0.033 | 0.277 (OCSVM) | 3 |
| OPPORTUNITY | 13 | 0.128 | 0.051 | 0.578 (MCD) | 6 |
| cicids | 5 | 0.425 | 0.280 | 0.388 (OCSVM) | 1 |
| room-occupancy | 2 | 0.629 | 0.623 | 0.815 (OCSVM) | 10 |
| creditcard | 1 | 0.197 | 0.117 | 0.132 (USAD) | 1 |
| PSM | 1 | 0.686 | 0.555 | 0.776 (CNN) | 2 |
| GECCO | 1 | 0.490 | 0.177 | 0.446 (LSTMAD) | 1 |
| CalIt2 | 1 | 0.219 | 0.414 | 0.595 (USAD) | 18 |
| metro | 1 | 0.054 | 0.059 | 0.086 (TranAD) | 8 |
| swan | 1 | 0.850 | 0.887 | 0.897 (OFA) | 7 |
| Genesis | 1 | 0.935 | 0.007 | 0.737 (KMeansAD) | 1 |

## Ours, one model distilled from the four (half teachers, half labels), frozen inference settings: paired differences

Ours minus theirs per series; 95% bootstrap interval; Wilcoxon signed-rank p; wins and losses beyond 0.01.

| Against | Difference | 95% CI | p | Wins / losses |
|---|---|---|---|---|
| PCA | +0.154 | +0.122 to +0.186 | 0.0000 | 224 / 97 |
| OmniAnomaly | +0.154 | +0.123 to +0.186 | 0.0000 | 224 / 96 |
| OFA | +0.180 | +0.148 to +0.212 | 0.0000 | 237 / 86 |
| CNN | +0.210 | +0.182 to +0.240 | 0.0000 | 271 / 54 |
| IForest | +0.219 | +0.190 to +0.249 | 0.0000 | 272 / 57 |

## Ours, one model distilled from the four (half teachers, half labels), frozen inference settings: by dataset

Rank is our place among the 24 published detectors' dataset means (1 = above all of them).

| Dataset | Series | Ours | PCA | Best published on this dataset | Rank of ours (of 25) |
|---|---|---|---|---|---|
| SVDB | 78 | 0.456 | 0.437 | 0.445 (OFA) | 1 |
| SMAP | 48 | 0.655 | 0.306 | 0.387 (IForest) | 1 |
| MITDB | 47 | 0.409 | 0.230 | 0.288 (CNN) | 1 |
| GutenTAG | 30 | 0.639 | 0.469 | 0.470 (OmniAnomaly) | 1 |
| Exathlon | 30 | 0.649 | 0.512 | 0.512 (PCA) | 1 |
| MSL | 26 | 0.644 | 0.354 | 0.431 (IForest) | 1 |
| Daphnet | 26 | 0.235 | 0.283 | 0.378 (KMeansAD) | 20 |
| SMD | 18 | 0.482 | 0.450 | 0.486 (KMeansAD) | 2 |
| GHL | 14 | 0.187 | 0.033 | 0.277 (OCSVM) | 3 |
| OPPORTUNITY | 13 | 0.496 | 0.051 | 0.578 (MCD) | 2 |
| cicids | 5 | 0.472 | 0.280 | 0.388 (OCSVM) | 1 |
| room-occupancy | 2 | 0.654 | 0.623 | 0.815 (OCSVM) | 9 |
| creditcard | 1 | 0.185 | 0.117 | 0.132 (USAD) | 1 |
| PSM | 1 | 0.684 | 0.555 | 0.776 (CNN) | 2 |
| GECCO | 1 | 0.420 | 0.177 | 0.446 (LSTMAD) | 2 |
| CalIt2 | 1 | 0.281 | 0.414 | 0.595 (USAD) | 16 |
| metro | 1 | 0.054 | 0.059 | 0.086 (TranAD) | 8 |
| swan | 1 | 0.892 | 0.887 | 0.897 (OFA) | 3 |
| Genesis | 1 | 0.982 | 0.007 | 0.737 (KMeansAD) | 1 |

## Ours, one model distilled from the four (half teachers, half labels), student seed 4: paired differences

Ours minus theirs per series; 95% bootstrap interval; Wilcoxon signed-rank p; wins and losses beyond 0.01.

| Against | Difference | 95% CI | p | Wins / losses |
|---|---|---|---|---|
| PCA | +0.157 | +0.124 to +0.189 | 0.0000 | 227 / 94 |
| OmniAnomaly | +0.157 | +0.125 to +0.189 | 0.0000 | 225 / 94 |
| OFA | +0.182 | +0.152 to +0.214 | 0.0000 | 240 / 82 |
| CNN | +0.213 | +0.184 to +0.243 | 0.0000 | 274 / 52 |
| IForest | +0.221 | +0.192 to +0.252 | 0.0000 | 267 / 61 |

## Ours, one model distilled from the four (half teachers, half labels), student seed 4: by dataset

Rank is our place among the 24 published detectors' dataset means (1 = above all of them).

| Dataset | Series | Ours | PCA | Best published on this dataset | Rank of ours (of 25) |
|---|---|---|---|---|---|
| SVDB | 78 | 0.468 | 0.437 | 0.445 (OFA) | 1 |
| SMAP | 48 | 0.650 | 0.306 | 0.387 (IForest) | 1 |
| MITDB | 47 | 0.428 | 0.230 | 0.288 (CNN) | 1 |
| GutenTAG | 30 | 0.650 | 0.469 | 0.470 (OmniAnomaly) | 1 |
| Exathlon | 30 | 0.644 | 0.512 | 0.512 (PCA) | 1 |
| MSL | 26 | 0.581 | 0.354 | 0.431 (IForest) | 1 |
| Daphnet | 26 | 0.238 | 0.283 | 0.378 (KMeansAD) | 20 |
| SMD | 18 | 0.500 | 0.450 | 0.486 (KMeansAD) | 1 |
| GHL | 14 | 0.169 | 0.033 | 0.277 (OCSVM) | 3 |
| OPPORTUNITY | 13 | 0.537 | 0.051 | 0.578 (MCD) | 2 |
| cicids | 5 | 0.472 | 0.280 | 0.388 (OCSVM) | 1 |
| room-occupancy | 2 | 0.693 | 0.623 | 0.815 (OCSVM) | 6 |
| creditcard | 1 | 0.185 | 0.117 | 0.132 (USAD) | 1 |
| PSM | 1 | 0.689 | 0.555 | 0.776 (CNN) | 2 |
| GECCO | 1 | 0.402 | 0.177 | 0.446 (LSTMAD) | 3 |
| CalIt2 | 1 | 0.302 | 0.414 | 0.595 (USAD) | 10 |
| metro | 1 | 0.046 | 0.059 | 0.086 (TranAD) | 12 |
| swan | 1 | 0.892 | 0.887 | 0.897 (OFA) | 3 |
| Genesis | 1 | 0.982 | 0.007 | 0.737 (KMeansAD) | 1 |

## Post-evaluation variant: one model distilled from the four, channels with fewer than 32 distinct values left out: paired differences

Ours minus theirs per series; 95% bootstrap interval; Wilcoxon signed-rank p; wins and losses beyond 0.01.

| Against | Difference | 95% CI | p | Wins / losses |
|---|---|---|---|---|
| PCA | +0.161 | +0.129 to +0.193 | 0.0000 | 221 / 103 |
| OmniAnomaly | +0.161 | +0.129 to +0.193 | 0.0000 | 221 / 103 |
| OFA | +0.186 | +0.155 to +0.219 | 0.0000 | 237 / 88 |
| CNN | +0.217 | +0.188 to +0.247 | 0.0000 | 271 / 53 |
| IForest | +0.225 | +0.195 to +0.256 | 0.0000 | 269 / 57 |

## Post-evaluation variant: one model distilled from the four, channels with fewer than 32 distinct values left out: by dataset

Rank is our place among the 24 published detectors' dataset means (1 = above all of them).

| Dataset | Series | Ours | PCA | Best published on this dataset | Rank of ours (of 25) |
|---|---|---|---|---|---|
| SVDB | 78 | 0.456 | 0.437 | 0.445 (OFA) | 1 |
| SMAP | 48 | 0.655 | 0.306 | 0.387 (IForest) | 1 |
| MITDB | 47 | 0.409 | 0.230 | 0.288 (CNN) | 1 |
| GutenTAG | 30 | 0.689 | 0.469 | 0.470 (OmniAnomaly) | 1 |
| Exathlon | 30 | 0.668 | 0.512 | 0.512 (PCA) | 1 |
| MSL | 26 | 0.644 | 0.354 | 0.431 (IForest) | 1 |
| Daphnet | 26 | 0.235 | 0.283 | 0.378 (KMeansAD) | 20 |
| SMD | 18 | 0.472 | 0.450 | 0.486 (KMeansAD) | 2 |
| GHL | 14 | 0.216 | 0.033 | 0.277 (OCSVM) | 2 |
| OPPORTUNITY | 13 | 0.496 | 0.051 | 0.578 (MCD) | 2 |
| cicids | 5 | 0.473 | 0.280 | 0.388 (OCSVM) | 1 |
| room-occupancy | 2 | 0.654 | 0.623 | 0.815 (OCSVM) | 9 |
| creditcard | 1 | 0.185 | 0.117 | 0.132 (USAD) | 1 |
| PSM | 1 | 0.684 | 0.555 | 0.776 (CNN) | 2 |
| GECCO | 1 | 0.420 | 0.177 | 0.446 (LSTMAD) | 2 |
| CalIt2 | 1 | 0.281 | 0.414 | 0.595 (USAD) | 16 |
| metro | 1 | 0.054 | 0.059 | 0.086 (TranAD) | 8 |
| swan | 1 | 0.849 | 0.887 | 0.897 (OFA) | 7 |
| Genesis | 1 | 0.982 | 0.007 | 0.737 (KMeansAD) | 1 |

## Post-evaluation variant: one model distilled from the four (student seed 4), channels with fewer than 32 distinct values left out: paired differences

Ours minus theirs per series; 95% bootstrap interval; Wilcoxon signed-rank p; wins and losses beyond 0.01.

| Against | Difference | 95% CI | p | Wins / losses |
|---|---|---|---|---|
| PCA | +0.163 | +0.131 to +0.196 | 0.0000 | 225 / 97 |
| OmniAnomaly | +0.163 | +0.131 to +0.197 | 0.0000 | 223 / 96 |
| OFA | +0.189 | +0.157 to +0.221 | 0.0000 | 238 / 84 |
| CNN | +0.219 | +0.191 to +0.249 | 0.0000 | 273 / 49 |
| IForest | +0.228 | +0.197 to +0.259 | 0.0000 | 266 / 62 |

## Post-evaluation variant: one model distilled from the four (student seed 4), channels with fewer than 32 distinct values left out: by dataset

Rank is our place among the 24 published detectors' dataset means (1 = above all of them).

| Dataset | Series | Ours | PCA | Best published on this dataset | Rank of ours (of 25) |
|---|---|---|---|---|---|
| SVDB | 78 | 0.468 | 0.437 | 0.445 (OFA) | 1 |
| SMAP | 48 | 0.650 | 0.306 | 0.387 (IForest) | 1 |
| MITDB | 47 | 0.428 | 0.230 | 0.288 (CNN) | 1 |
| GutenTAG | 30 | 0.700 | 0.469 | 0.470 (OmniAnomaly) | 1 |
| Exathlon | 30 | 0.665 | 0.512 | 0.512 (PCA) | 1 |
| MSL | 26 | 0.581 | 0.354 | 0.431 (IForest) | 1 |
| Daphnet | 26 | 0.238 | 0.283 | 0.378 (KMeansAD) | 20 |
| SMD | 18 | 0.497 | 0.450 | 0.486 (KMeansAD) | 1 |
| GHL | 14 | 0.179 | 0.033 | 0.277 (OCSVM) | 3 |
| OPPORTUNITY | 13 | 0.537 | 0.051 | 0.578 (MCD) | 2 |
| cicids | 5 | 0.472 | 0.280 | 0.388 (OCSVM) | 1 |
| room-occupancy | 2 | 0.693 | 0.623 | 0.815 (OCSVM) | 6 |
| creditcard | 1 | 0.185 | 0.117 | 0.132 (USAD) | 1 |
| PSM | 1 | 0.689 | 0.555 | 0.776 (CNN) | 2 |
| GECCO | 1 | 0.402 | 0.177 | 0.446 (LSTMAD) | 3 |
| CalIt2 | 1 | 0.302 | 0.414 | 0.595 (USAD) | 10 |
| metro | 1 | 0.046 | 0.059 | 0.086 (TranAD) | 12 |
| swan | 1 | 0.848 | 0.887 | 0.897 (OFA) | 7 |
| Genesis | 1 | 0.982 | 0.007 | 0.737 (KMeansAD) | 1 |

## Post-hoc variant: mean of four models, prefix and later data scored apart + alignment: paired differences

Ours minus theirs per series; 95% bootstrap interval; Wilcoxon signed-rank p; wins and losses beyond 0.01.

| Against | Difference | 95% CI | p | Wins / losses |
|---|---|---|---|---|
| PCA | +0.174 | +0.144 to +0.206 | 0.0000 | 234 / 82 |
| OmniAnomaly | +0.174 | +0.144 to +0.206 | 0.0000 | 235 / 83 |
| OFA | +0.199 | +0.168 to +0.232 | 0.0000 | 238 / 79 |
| CNN | +0.230 | +0.203 to +0.260 | 0.0000 | 282 / 39 |
| IForest | +0.238 | +0.209 to +0.270 | 0.0000 | 274 / 51 |

## Post-hoc variant: mean of four models, prefix and later data scored apart + alignment: by dataset

Rank is our place among the 24 published detectors' dataset means (1 = above all of them).

| Dataset | Series | Ours | PCA | Best published on this dataset | Rank of ours (of 25) |
|---|---|---|---|---|---|
| SVDB | 78 | 0.469 | 0.437 | 0.445 (OFA) | 1 |
| SMAP | 48 | 0.722 | 0.306 | 0.387 (IForest) | 1 |
| MITDB | 47 | 0.440 | 0.230 | 0.288 (CNN) | 1 |
| GutenTAG | 30 | 0.676 | 0.469 | 0.470 (OmniAnomaly) | 1 |
| Exathlon | 30 | 0.658 | 0.512 | 0.512 (PCA) | 1 |
| MSL | 26 | 0.662 | 0.354 | 0.431 (IForest) | 1 |
| Daphnet | 26 | 0.244 | 0.283 | 0.378 (KMeansAD) | 20 |
| SMD | 18 | 0.539 | 0.450 | 0.486 (KMeansAD) | 1 |
| GHL | 14 | 0.217 | 0.033 | 0.277 (OCSVM) | 2 |
| OPPORTUNITY | 13 | 0.310 | 0.051 | 0.578 (MCD) | 2 |
| cicids | 5 | 0.434 | 0.280 | 0.388 (OCSVM) | 1 |
| room-occupancy | 2 | 0.719 | 0.623 | 0.815 (OCSVM) | 4 |
| creditcard | 1 | 0.197 | 0.117 | 0.132 (USAD) | 1 |
| PSM | 1 | 0.725 | 0.555 | 0.776 (CNN) | 2 |
| GECCO | 1 | 0.492 | 0.177 | 0.446 (LSTMAD) | 1 |
| CalIt2 | 1 | 0.242 | 0.414 | 0.595 (USAD) | 17 |
| metro | 1 | 0.054 | 0.059 | 0.086 (TranAD) | 9 |
| swan | 1 | 0.897 | 0.887 | 0.897 (OFA) | 1 |
| Genesis | 1 | 0.974 | 0.007 | 0.737 (KMeansAD) | 1 |

## Post-hoc variant: single model, prefix and later data scored apart + alignment: paired differences

Ours minus theirs per series; 95% bootstrap interval; Wilcoxon signed-rank p; wins and losses beyond 0.01.

| Against | Difference | 95% CI | p | Wins / losses |
|---|---|---|---|---|
| PCA | +0.151 | +0.123 to +0.181 | 0.0000 | 222 / 94 |
| OmniAnomaly | +0.152 | +0.123 to +0.182 | 0.0000 | 223 / 91 |
| OFA | +0.177 | +0.147 to +0.206 | 0.0000 | 233 / 89 |
| CNN | +0.208 | +0.181 to +0.236 | 0.0000 | 275 / 49 |
| IForest | +0.216 | +0.187 to +0.248 | 0.0000 | 266 / 57 |

## Post-hoc variant: single model, prefix and later data scored apart + alignment: by dataset

Rank is our place among the 24 published detectors' dataset means (1 = above all of them).

| Dataset | Series | Ours | PCA | Best published on this dataset | Rank of ours (of 25) |
|---|---|---|---|---|---|
| SVDB | 78 | 0.457 | 0.437 | 0.445 (OFA) | 1 |
| SMAP | 48 | 0.702 | 0.306 | 0.387 (IForest) | 1 |
| MITDB | 47 | 0.405 | 0.230 | 0.288 (CNN) | 1 |
| GutenTAG | 30 | 0.688 | 0.469 | 0.470 (OmniAnomaly) | 1 |
| Exathlon | 30 | 0.653 | 0.512 | 0.512 (PCA) | 1 |
| MSL | 26 | 0.606 | 0.354 | 0.431 (IForest) | 1 |
| Daphnet | 26 | 0.266 | 0.283 | 0.378 (KMeansAD) | 14 |
| SMD | 18 | 0.533 | 0.450 | 0.486 (KMeansAD) | 1 |
| GHL | 14 | 0.158 | 0.033 | 0.277 (OCSVM) | 3 |
| OPPORTUNITY | 13 | 0.121 | 0.051 | 0.578 (MCD) | 6 |
| cicids | 5 | 0.423 | 0.280 | 0.388 (OCSVM) | 1 |
| room-occupancy | 2 | 0.677 | 0.623 | 0.815 (OCSVM) | 8 |
| creditcard | 1 | 0.193 | 0.117 | 0.132 (USAD) | 1 |
| PSM | 1 | 0.728 | 0.555 | 0.776 (CNN) | 2 |
| GECCO | 1 | 0.500 | 0.177 | 0.446 (LSTMAD) | 1 |
| CalIt2 | 1 | 0.219 | 0.414 | 0.595 (USAD) | 18 |
| metro | 1 | 0.053 | 0.059 | 0.086 (TranAD) | 9 |
| swan | 1 | 0.900 | 0.887 | 0.897 (OFA) | 1 |
| Genesis | 1 | 0.974 | 0.007 | 0.737 (KMeansAD) | 1 |

## Baselines the benchmark does not include, run by us

Input is what the baseline sees: the test split only (the benchmark's protocol for detectors that need no training) or the train split as a normal prefix followed by the test split, as ours. Each is compared with ours on the series it covers; a rerun covers fewer series where it runs out of GPU memory.

| Baseline | Input | Series | Mean | Best published on the same series | Ours on the same series | Difference | 95% CI | p | Wins / losses |
|---|---|---|---|---|---|---|---|---|---|
| Time-RCD (zero-shot, univariate checkpoint per channel, mean over channels) | test only | 344 | 0.333 | 0.348 (PCA) | 0.508 (Ours, mean of four models, frozen inference + prefix calibration + RMS over channels) | +0.175 | +0.150 to +0.204 | 0.0000 | 259 / 63 |
| Time-RCD (zero-shot, univariate checkpoint per channel, mean over channels) | test only | 344 | 0.333 | 0.348 (PCA) | 0.490 (Ours, single model (seed 0), frozen inference + prefix calibration + RMS over channels) | +0.157 | +0.133 to +0.186 | 0.0000 | 246 / 77 |
| Time-RCD (zero-shot, univariate checkpoint per channel, mean over channels) | test only | 344 | 0.333 | 0.348 (PCA) | 0.514 (Post-evaluation variant: mean of four models, channels with fewer than 32 distinct values left out) | +0.181 | +0.155 to +0.210 | 0.0000 | 258 / 59 |
| Time-RCD (zero-shot, univariate checkpoint per channel, mean over channels) | test only | 344 | 0.333 | 0.348 (PCA) | 0.495 (Post-evaluation variant: single model (seed 0), channels with fewer than 32 distinct values left out) | +0.162 | +0.138 to +0.191 | 0.0000 | 245 / 72 |
| Time-RCD (zero-shot, univariate checkpoint per channel, mean over channels) | test only | 344 | 0.333 | 0.348 (PCA) | 0.502 (Ours, one model distilled from the four (half teachers, half labels), frozen inference settings) | +0.169 | +0.141 to +0.198 | 0.0000 | 248 / 71 |
| Time-RCD (zero-shot, univariate checkpoint per channel, mean over channels) | test only | 344 | 0.333 | 0.348 (PCA) | 0.504 (Ours, one model distilled from the four (half teachers, half labels), student seed 4) | +0.171 | +0.144 to +0.200 | 0.0000 | 249 / 78 |
| Time-RCD (zero-shot, univariate checkpoint per channel, mean over channels) | test only | 344 | 0.333 | 0.348 (PCA) | 0.508 (Post-evaluation variant: one model distilled from the four, channels with fewer than 32 distinct values left out) | +0.175 | +0.147 to +0.205 | 0.0000 | 246 / 67 |
| Time-RCD (zero-shot, univariate checkpoint per channel, mean over channels) | test only | 344 | 0.333 | 0.348 (PCA) | 0.511 (Post-evaluation variant: one model distilled from the four (student seed 4), channels with fewer than 32 distinct values left out) | +0.178 | +0.151 to +0.206 | 0.0000 | 249 / 73 |
| Time-RCD (zero-shot, univariate checkpoint per channel, mean over channels) | test only | 344 | 0.333 | 0.348 (PCA) | 0.522 (Post-hoc variant: mean of four models, prefix and later data scored apart + alignment) | +0.189 | +0.161 to +0.218 | 0.0000 | 264 / 60 |
| Time-RCD (zero-shot, univariate checkpoint per channel, mean over channels) | test only | 344 | 0.333 | 0.348 (PCA) | 0.499 (Post-hoc variant: single model, prefix and later data scored apart + alignment) | +0.166 | +0.141 to +0.195 | 0.0000 | 250 / 70 |
| Time-RCD (zero-shot, multivariate checkpoint) | test only | 267 | 0.320 | 0.372 (PCA) | 0.536 (Ours, mean of four models, frozen inference + prefix calibration + RMS over channels) | +0.216 | +0.184 to +0.248 | 0.0000 | 206 / 38 |
| Time-RCD (zero-shot, multivariate checkpoint) | test only | 267 | 0.320 | 0.372 (PCA) | 0.522 (Ours, single model (seed 0), frozen inference + prefix calibration + RMS over channels) | +0.203 | +0.171 to +0.234 | 0.0000 | 204 / 40 |
| Time-RCD (zero-shot, multivariate checkpoint) | test only | 267 | 0.320 | 0.372 (PCA) | 0.541 (Post-evaluation variant: mean of four models, channels with fewer than 32 distinct values left out) | +0.222 | +0.189 to +0.253 | 0.0000 | 209 / 36 |
| Time-RCD (zero-shot, multivariate checkpoint) | test only | 267 | 0.320 | 0.372 (PCA) | 0.528 (Post-evaluation variant: single model (seed 0), channels with fewer than 32 distinct values left out) | +0.208 | +0.177 to +0.239 | 0.0000 | 206 / 39 |
| Time-RCD (zero-shot, multivariate checkpoint) | test only | 267 | 0.320 | 0.372 (PCA) | 0.520 (Ours, one model distilled from the four (half teachers, half labels), frozen inference settings) | +0.200 | +0.167 to +0.233 | 0.0000 | 205 / 43 |
| Time-RCD (zero-shot, multivariate checkpoint) | test only | 267 | 0.320 | 0.372 (PCA) | 0.523 (Ours, one model distilled from the four (half teachers, half labels), student seed 4) | +0.203 | +0.171 to +0.236 | 0.0000 | 199 / 45 |
| Time-RCD (zero-shot, multivariate checkpoint) | test only | 267 | 0.320 | 0.372 (PCA) | 0.527 (Post-evaluation variant: one model distilled from the four, channels with fewer than 32 distinct values left out) | +0.207 | +0.175 to +0.240 | 0.0000 | 206 / 41 |
| Time-RCD (zero-shot, multivariate checkpoint) | test only | 267 | 0.320 | 0.372 (PCA) | 0.531 (Post-evaluation variant: one model distilled from the four (student seed 4), channels with fewer than 32 distinct values left out) | +0.212 | +0.179 to +0.245 | 0.0000 | 201 / 42 |
| Time-RCD (zero-shot, multivariate checkpoint) | test only | 267 | 0.320 | 0.372 (PCA) | 0.549 (Post-hoc variant: mean of four models, prefix and later data scored apart + alignment) | +0.229 | +0.195 to +0.263 | 0.0000 | 212 / 37 |
| Time-RCD (zero-shot, multivariate checkpoint) | test only | 267 | 0.320 | 0.372 (PCA) | 0.532 (Post-hoc variant: single model, prefix and later data scored apart + alignment) | +0.212 | +0.180 to +0.244 | 0.0000 | 208 / 35 |
| Syntropic (prefix statistics + Time-RCD, per channel, mean over channels; reads the train split) | train + test | 344 | 0.360 | 0.348 (PCA) | 0.508 (Ours, mean of four models, frozen inference + prefix calibration + RMS over channels) | +0.148 | +0.118 to +0.179 | 0.0000 | 222 / 96 |
| Syntropic (prefix statistics + Time-RCD, per channel, mean over channels; reads the train split) | train + test | 344 | 0.360 | 0.348 (PCA) | 0.490 (Ours, single model (seed 0), frozen inference + prefix calibration + RMS over channels) | +0.130 | +0.101 to +0.160 | 0.0000 | 210 / 110 |
| Syntropic (prefix statistics + Time-RCD, per channel, mean over channels; reads the train split) | train + test | 344 | 0.360 | 0.348 (PCA) | 0.514 (Post-evaluation variant: mean of four models, channels with fewer than 32 distinct values left out) | +0.154 | +0.123 to +0.185 | 0.0000 | 224 / 96 |
| Syntropic (prefix statistics + Time-RCD, per channel, mean over channels; reads the train split) | train + test | 344 | 0.360 | 0.348 (PCA) | 0.495 (Post-evaluation variant: single model (seed 0), channels with fewer than 32 distinct values left out) | +0.135 | +0.105 to +0.165 | 0.0000 | 209 / 111 |
| Syntropic (prefix statistics + Time-RCD, per channel, mean over channels; reads the train split) | train + test | 344 | 0.360 | 0.348 (PCA) | 0.502 (Ours, one model distilled from the four (half teachers, half labels), frozen inference settings) | +0.141 | +0.109 to +0.174 | 0.0000 | 209 / 104 |
| Syntropic (prefix statistics + Time-RCD, per channel, mean over channels; reads the train split) | train + test | 344 | 0.360 | 0.348 (PCA) | 0.504 (Ours, one model distilled from the four (half teachers, half labels), student seed 4) | +0.144 | +0.111 to +0.176 | 0.0000 | 217 / 99 |
| Syntropic (prefix statistics + Time-RCD, per channel, mean over channels; reads the train split) | train + test | 344 | 0.360 | 0.348 (PCA) | 0.508 (Post-evaluation variant: one model distilled from the four, channels with fewer than 32 distinct values left out) | +0.148 | +0.116 to +0.181 | 0.0000 | 212 / 104 |
| Syntropic (prefix statistics + Time-RCD, per channel, mean over channels; reads the train split) | train + test | 344 | 0.360 | 0.348 (PCA) | 0.511 (Post-evaluation variant: one model distilled from the four (student seed 4), channels with fewer than 32 distinct values left out) | +0.150 | +0.118 to +0.182 | 0.0000 | 218 / 97 |
| Syntropic (prefix statistics + Time-RCD, per channel, mean over channels; reads the train split) | train + test | 344 | 0.360 | 0.348 (PCA) | 0.522 (Post-hoc variant: mean of four models, prefix and later data scored apart + alignment) | +0.161 | +0.130 to +0.194 | 0.0000 | 228 / 95 |
| Syntropic (prefix statistics + Time-RCD, per channel, mean over channels; reads the train split) | train + test | 344 | 0.360 | 0.348 (PCA) | 0.499 (Post-hoc variant: single model, prefix and later data scored apart + alignment) | +0.139 | +0.110 to +0.170 | 0.0000 | 212 / 103 |
| TSPulse (zero-shot) | test only | 344 | 0.343 | 0.348 (PCA) | 0.508 (Ours, mean of four models, frozen inference + prefix calibration + RMS over channels) | +0.166 | +0.134 to +0.199 | 0.0000 | 231 / 95 |
| TSPulse (zero-shot) | test only | 344 | 0.343 | 0.348 (PCA) | 0.490 (Ours, single model (seed 0), frozen inference + prefix calibration + RMS over channels) | +0.148 | +0.118 to +0.179 | 0.0000 | 229 / 98 |
| TSPulse (zero-shot) | test only | 344 | 0.343 | 0.348 (PCA) | 0.514 (Post-evaluation variant: mean of four models, channels with fewer than 32 distinct values left out) | +0.171 | +0.139 to +0.204 | 0.0000 | 229 / 95 |
| TSPulse (zero-shot) | test only | 344 | 0.343 | 0.348 (PCA) | 0.495 (Post-evaluation variant: single model (seed 0), channels with fewer than 32 distinct values left out) | +0.153 | +0.122 to +0.184 | 0.0000 | 228 / 97 |
| TSPulse (zero-shot) | test only | 344 | 0.343 | 0.348 (PCA) | 0.502 (Ours, one model distilled from the four (half teachers, half labels), frozen inference settings) | +0.159 | +0.126 to +0.194 | 0.0000 | 221 / 104 |
| TSPulse (zero-shot) | test only | 344 | 0.343 | 0.348 (PCA) | 0.504 (Ours, one model distilled from the four (half teachers, half labels), student seed 4) | +0.162 | +0.128 to +0.197 | 0.0000 | 221 / 104 |
| TSPulse (zero-shot) | test only | 344 | 0.343 | 0.348 (PCA) | 0.508 (Post-evaluation variant: one model distilled from the four, channels with fewer than 32 distinct values left out) | +0.166 | +0.132 to +0.201 | 0.0000 | 219 / 106 |
| TSPulse (zero-shot) | test only | 344 | 0.343 | 0.348 (PCA) | 0.511 (Post-evaluation variant: one model distilled from the four (student seed 4), channels with fewer than 32 distinct values left out) | +0.168 | +0.134 to +0.205 | 0.0000 | 221 / 104 |
| TSPulse (zero-shot) | test only | 344 | 0.343 | 0.348 (PCA) | 0.522 (Post-hoc variant: mean of four models, prefix and later data scored apart + alignment) | +0.179 | +0.147 to +0.213 | 0.0000 | 234 / 93 |
| TSPulse (zero-shot) | test only | 344 | 0.343 | 0.348 (PCA) | 0.499 (Post-hoc variant: single model, prefix and later data scored apart + alignment) | +0.156 | +0.126 to +0.189 | 0.0000 | 232 / 93 |
| AxonAD (trained per series on the prefix, TSB-AD hyperparameters) | train + test | 344 | 0.423 | 0.348 (PCA) | 0.508 (Ours, mean of four models, frozen inference + prefix calibration + RMS over channels) | +0.085 | +0.055 to +0.116 | 0.0000 | 197 / 122 |
| AxonAD (trained per series on the prefix, TSB-AD hyperparameters) | train + test | 344 | 0.423 | 0.348 (PCA) | 0.490 (Ours, single model (seed 0), frozen inference + prefix calibration + RMS over channels) | +0.067 | +0.039 to +0.097 | 0.0000 | 195 / 124 |
| AxonAD (trained per series on the prefix, TSB-AD hyperparameters) | train + test | 344 | 0.423 | 0.348 (PCA) | 0.514 (Post-evaluation variant: mean of four models, channels with fewer than 32 distinct values left out) | +0.091 | +0.061 to +0.121 | 0.0000 | 200 / 118 |
| AxonAD (trained per series on the prefix, TSB-AD hyperparameters) | train + test | 344 | 0.423 | 0.348 (PCA) | 0.495 (Post-evaluation variant: single model (seed 0), channels with fewer than 32 distinct values left out) | +0.072 | +0.044 to +0.102 | 0.0000 | 196 / 119 |
| AxonAD (trained per series on the prefix, TSB-AD hyperparameters) | train + test | 344 | 0.423 | 0.348 (PCA) | 0.502 (Ours, one model distilled from the four (half teachers, half labels), frozen inference settings) | +0.078 | +0.047 to +0.111 | 0.0000 | 190 / 133 |
| AxonAD (trained per series on the prefix, TSB-AD hyperparameters) | train + test | 344 | 0.423 | 0.348 (PCA) | 0.504 (Ours, one model distilled from the four (half teachers, half labels), student seed 4) | +0.081 | +0.049 to +0.113 | 0.0000 | 192 / 135 |
| AxonAD (trained per series on the prefix, TSB-AD hyperparameters) | train + test | 344 | 0.423 | 0.348 (PCA) | 0.508 (Post-evaluation variant: one model distilled from the four, channels with fewer than 32 distinct values left out) | +0.085 | +0.054 to +0.117 | 0.0000 | 191 / 127 |
| AxonAD (trained per series on the prefix, TSB-AD hyperparameters) | train + test | 344 | 0.423 | 0.348 (PCA) | 0.511 (Post-evaluation variant: one model distilled from the four (student seed 4), channels with fewer than 32 distinct values left out) | +0.088 | +0.056 to +0.120 | 0.0000 | 191 / 131 |
| AxonAD (trained per series on the prefix, TSB-AD hyperparameters) | train + test | 344 | 0.423 | 0.348 (PCA) | 0.522 (Post-hoc variant: mean of four models, prefix and later data scored apart + alignment) | +0.098 | +0.068 to +0.130 | 0.0000 | 204 / 118 |
| AxonAD (trained per series on the prefix, TSB-AD hyperparameters) | train + test | 344 | 0.423 | 0.348 (PCA) | 0.499 (Post-hoc variant: single model, prefix and later data scored apart + alignment) | +0.076 | +0.047 to +0.107 | 0.0000 | 195 / 124 |
| TimesFM (zero-shot, per channel, mean over channels) | test only | 343 | 0.194 | 0.346 (PCA) | 0.507 (Ours, mean of four models, frozen inference + prefix calibration + RMS over channels) | +0.314 | +0.284 to +0.345 | 0.0000 | 301 / 22 |
| TimesFM (zero-shot, per channel, mean over channels) | test only | 343 | 0.194 | 0.346 (PCA) | 0.489 (Ours, single model (seed 0), frozen inference + prefix calibration + RMS over channels) | +0.296 | +0.268 to +0.326 | 0.0000 | 303 / 24 |
| TimesFM (zero-shot, per channel, mean over channels) | test only | 343 | 0.194 | 0.346 (PCA) | 0.513 (Post-evaluation variant: mean of four models, channels with fewer than 32 distinct values left out) | +0.319 | +0.289 to +0.352 | 0.0000 | 302 / 22 |
| TimesFM (zero-shot, per channel, mean over channels) | test only | 343 | 0.194 | 0.346 (PCA) | 0.494 (Post-evaluation variant: single model (seed 0), channels with fewer than 32 distinct values left out) | +0.301 | +0.272 to +0.331 | 0.0000 | 302 / 23 |
| TimesFM (zero-shot, per channel, mean over channels) | test only | 343 | 0.194 | 0.346 (PCA) | 0.501 (Ours, one model distilled from the four (half teachers, half labels), frozen inference settings) | +0.307 | +0.277 to +0.340 | 0.0000 | 302 / 27 |
| TimesFM (zero-shot, per channel, mean over channels) | test only | 343 | 0.194 | 0.346 (PCA) | 0.503 (Ours, one model distilled from the four (half teachers, half labels), student seed 4) | +0.310 | +0.278 to +0.343 | 0.0000 | 299 / 28 |
| TimesFM (zero-shot, per channel, mean over channels) | test only | 343 | 0.194 | 0.346 (PCA) | 0.507 (Post-evaluation variant: one model distilled from the four, channels with fewer than 32 distinct values left out) | +0.314 | +0.283 to +0.347 | 0.0000 | 298 / 27 |
| TimesFM (zero-shot, per channel, mean over channels) | test only | 343 | 0.194 | 0.346 (PCA) | 0.510 (Post-evaluation variant: one model distilled from the four (student seed 4), channels with fewer than 32 distinct values left out) | +0.316 | +0.284 to +0.350 | 0.0000 | 297 / 28 |
| TimesFM (zero-shot, per channel, mean over channels) | test only | 343 | 0.194 | 0.346 (PCA) | 0.521 (Post-hoc variant: mean of four models, prefix and later data scored apart + alignment) | +0.327 | +0.297 to +0.360 | 0.0000 | 307 / 20 |
| TimesFM (zero-shot, per channel, mean over channels) | test only | 343 | 0.194 | 0.346 (PCA) | 0.498 (Post-hoc variant: single model, prefix and later data scored apart + alignment) | +0.304 | +0.275 to +0.335 | 0.0000 | 309 / 20 |
| MOMENT (zero-shot, per channel, mean over channels) | test only | 344 | 0.319 | 0.348 (PCA) | 0.508 (Ours, mean of four models, frozen inference + prefix calibration + RMS over channels) | +0.189 | +0.159 to +0.220 | 0.0000 | 244 / 73 |
| MOMENT (zero-shot, per channel, mean over channels) | test only | 344 | 0.319 | 0.348 (PCA) | 0.490 (Ours, single model (seed 0), frozen inference + prefix calibration + RMS over channels) | +0.171 | +0.143 to +0.200 | 0.0000 | 246 / 75 |
| MOMENT (zero-shot, per channel, mean over channels) | test only | 344 | 0.319 | 0.348 (PCA) | 0.514 (Post-evaluation variant: mean of four models, channels with fewer than 32 distinct values left out) | +0.195 | +0.165 to +0.226 | 0.0000 | 245 / 72 |
| MOMENT (zero-shot, per channel, mean over channels) | test only | 344 | 0.319 | 0.348 (PCA) | 0.495 (Post-evaluation variant: single model (seed 0), channels with fewer than 32 distinct values left out) | +0.176 | +0.147 to +0.206 | 0.0000 | 246 / 75 |
| MOMENT (zero-shot, per channel, mean over channels) | test only | 344 | 0.319 | 0.348 (PCA) | 0.502 (Ours, one model distilled from the four (half teachers, half labels), frozen inference settings) | +0.182 | +0.150 to +0.216 | 0.0000 | 241 / 82 |
| MOMENT (zero-shot, per channel, mean over channels) | test only | 344 | 0.319 | 0.348 (PCA) | 0.504 (Ours, one model distilled from the four (half teachers, half labels), student seed 4) | +0.185 | +0.153 to +0.219 | 0.0000 | 242 / 81 |
| MOMENT (zero-shot, per channel, mean over channels) | test only | 344 | 0.319 | 0.348 (PCA) | 0.508 (Post-evaluation variant: one model distilled from the four, channels with fewer than 32 distinct values left out) | +0.189 | +0.157 to +0.223 | 0.0000 | 242 / 86 |
| MOMENT (zero-shot, per channel, mean over channels) | test only | 344 | 0.319 | 0.348 (PCA) | 0.511 (Post-evaluation variant: one model distilled from the four (student seed 4), channels with fewer than 32 distinct values left out) | +0.192 | +0.159 to +0.226 | 0.0000 | 243 / 83 |
| MOMENT (zero-shot, per channel, mean over channels) | test only | 344 | 0.319 | 0.348 (PCA) | 0.522 (Post-hoc variant: mean of four models, prefix and later data scored apart + alignment) | +0.202 | +0.172 to +0.234 | 0.0000 | 253 / 71 |
| MOMENT (zero-shot, per channel, mean over channels) | test only | 344 | 0.319 | 0.348 (PCA) | 0.499 (Post-hoc variant: single model, prefix and later data scored apart + alignment) | +0.180 | +0.150 to +0.210 | 0.0000 | 251 / 74 |

## Reproduction check: our rerun of a published detector under the benchmark's protocol

| Detector | Published column | n | Ours | Published | Mean abs diff | Max abs diff | Pearson r |
|---|---|---|---|---|---|---|---|
| PCA (wrapper defaults) | PCA | 333 | 0.347 | 0.348 | 0.000 | 0.050 | 1.000 |
| Constant score | KNN | 344 | 0.142 | 0.188 | 0.052 | 0.561 | 0.848 |
