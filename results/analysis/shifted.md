<!-- Rendered from shifted.json; regenerate, do not edit. -->

# Operating-point shifts after the prefix

Mean VUS-PR. Moved series are tuning series whose data after the prefix was moved by `offset` prefix standard deviations, its spread around the prefix mean multiplied by `gain` (every channel of a univariate series, 50% of the varying channels of a multivariate one); labels are unchanged. In brackets: paired difference to Ours, single model (seed 0), frozen inference + prefix calibration + RMS over channels on the moved series, * where the Wilcoxon signed-rank p-value is below 0.05.

## Track SU (from the tuning split of U)

| Offset | Gain | Series | Base entry, before the move | Base entry | Single model + alignment (gate 3 sd, offset) | Single model + alignment (gate 3 sd, offset and spread) | Single model + alignment (gate 8 sd, offset) | P17a: prior with operating-point gaps, frozen inference | P17a + alignment | P17b: gaps in the prior + self-scaled query view, frozen inference | P17b + alignment | P17c: self-scaled query view only, frozen inference | P17c + alignment | Single model, no query window across the prefix boundary | P17a, no query window across the prefix boundary | P17b, no query window across the prefix boundary | P17c, no query window across the prefix boundary | P17b + alignment, no query window across the prefix boundary | Single model, prefix and later data scored apart | Post-hoc variant: single model, prefix and later data scored apart + alignment | Single model, prefix and later data scored apart + alignment + cross-channel views | Single model, prefix and later data scored apart + cross-channel views |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 2 | 1 | 30 | 0.616 | 0.539 | 0.540 (+0.001) | 0.540 (+0.001) | 0.540 (+0.001) | 0.533 (-0.007) | 0.533 (-0.007) | 0.534 (-0.006) | 0.534 (-0.005) | 0.524 (-0.015) | 0.525 (-0.014) | 0.576 (+0.037*) | 0.588 (+0.049*) | 0.570 (+0.031) | 0.566 (+0.027) | 0.571 (+0.032) |  |  |  |  |
| 4 | 1 | 30 | 0.616 | 0.504 | 0.602 (+0.098*) | 0.603 (+0.099*) | 0.505 (+0.001) | 0.507 (+0.003) | 0.594 (+0.090*) | 0.500 (-0.004) | 0.616 (+0.112*) | 0.497 (-0.008) | 0.609 (+0.105*) | 0.555 (+0.051*) | 0.564 (+0.060*) | 0.567 (+0.063*) | 0.553 (+0.049*) | 0.600 (+0.096*) | 0.562 (+0.058*) | 0.614 (+0.110*) | 0.614 (+0.110*) | 0.562 (+0.058*) |
| 8 | 1 | 30 | 0.616 | 0.496 | 0.613 (+0.117*) | 0.614 (+0.118*) | 0.566 (+0.070*) | 0.508 (+0.012) | 0.602 (+0.106*) | 0.496 (+0.000) | 0.629 (+0.133*) | 0.488 (-0.007) | 0.621 (+0.125*) | 0.545 (+0.049*) | 0.543 (+0.047*) | 0.564 (+0.068*) | 0.553 (+0.057*) | 0.614 (+0.118*) |  |  |  |  |
| 16 | 1 | 30 | 0.616 | 0.490 | 0.615 (+0.126*) | 0.618 (+0.128*) | 0.615 (+0.126*) | 0.497 (+0.007) | 0.598 (+0.108*) | 0.487 (-0.003) | 0.631 (+0.141*) | 0.480 (-0.010) | 0.622 (+0.132*) | 0.541 (+0.051*) | 0.530 (+0.040*) | 0.565 (+0.075*) | 0.539 (+0.050*) | 0.621 (+0.131*) | 0.550 (+0.060*) | 0.616 (+0.127*) | 0.616 (+0.127*) | 0.550 (+0.060*) |
| 64 | 1 | 30 | 0.616 | 0.392 | 0.601 (+0.209*) | 0.599 (+0.207*) | 0.601 (+0.209*) | 0.431 (+0.039) | 0.610 (+0.217*) | 0.487 (+0.095*) | 0.655 (+0.263*) | 0.457 (+0.065) | 0.634 (+0.242*) | 0.431 (+0.039*) | 0.505 (+0.112*) | 0.594 (+0.201*) | 0.529 (+0.137*) | 0.655 (+0.263*) |  |  |  |  |
| 16 | 2 | 30 | 0.616 | 0.474 | 0.566 (+0.092*) | 0.608 (+0.135*) | 0.566 (+0.092*) | 0.504 (+0.030*) | 0.601 (+0.127*) | 0.490 (+0.017) | 0.630 (+0.156*) | 0.483 (+0.009) | 0.618 (+0.144*) | 0.534 (+0.060*) | 0.543 (+0.070*) | 0.564 (+0.091*) | 0.541 (+0.068*) | 0.618 (+0.145*) | 0.544 (+0.071*) | 0.621 (+0.147*) | 0.621 (+0.147*) | 0.544 (+0.071*) |
| 16 | 0.5 | 30 | 0.616 | 0.451 | 0.547 (+0.096*) | 0.618 (+0.166*) | 0.547 (+0.096*) | 0.480 (+0.028) | 0.608 (+0.157*) | 0.483 (+0.032) | 0.635 (+0.184*) | 0.464 (+0.013) | 0.618 (+0.167*) | 0.492 (+0.041*) | 0.531 (+0.080*) | 0.564 (+0.113*) | 0.529 (+0.078*) | 0.627 (+0.176*) |  |  |  |  |

## Track SM (from the tuning split of M)

| Offset | Gain | Series | Base entry, before the move | Base entry | Single model + alignment (gate 3 sd, offset) | Single model + alignment (gate 3 sd, offset and spread) | Single model + alignment (gate 8 sd, offset) | P17a: prior with operating-point gaps, frozen inference | P17a + alignment | P17b: gaps in the prior + self-scaled query view, frozen inference | P17b + alignment | P17c: self-scaled query view only, frozen inference | P17c + alignment | Single model, no query window across the prefix boundary | P17a, no query window across the prefix boundary | P17b, no query window across the prefix boundary | P17c, no query window across the prefix boundary | P17b + alignment, no query window across the prefix boundary | Single model + cross-channel residual views (ridge 0.1) | Single model, prefix and later data scored apart | Post-hoc variant: single model, prefix and later data scored apart + alignment | Single model, prefix and later data scored apart + alignment + cross-channel views | Single model, prefix and later data scored apart + cross-channel views |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 2 | 1 | 17 | 0.656 | 0.596 | 0.596 (+0.000) | 0.596 (-0.000) | 0.596 (+0.000) |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| 4 | 1 | 17 | 0.656 | 0.587 | 0.624 (+0.038*) | 0.625 (+0.038*) | 0.587 (+0.000) | 0.586 (-0.001) | 0.630 (+0.043) | 0.603 (+0.016) | 0.650 (+0.063*) | 0.617 (+0.030) | 0.648 (+0.062*) | 0.611 (+0.025*) | 0.609 (+0.023) | 0.636 (+0.049*) | 0.640 (+0.053*) | 0.656 (+0.069*) | 0.611 (+0.024) | 0.611 (+0.024*) | 0.622 (+0.035*) | 0.632 (+0.046) | 0.633 (+0.047) |
| 8 | 1 | 17 | 0.656 | 0.581 | 0.632 (+0.052*) | 0.637 (+0.056*) | 0.598 (+0.017) |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| 16 | 1 | 17 | 0.656 | 0.565 | 0.635 (+0.069*) | 0.638 (+0.072*) | 0.635 (+0.069*) | 0.565 (-0.000) | 0.624 (+0.059) | 0.578 (+0.013) | 0.645 (+0.080*) | 0.583 (+0.018) | 0.644 (+0.079*) | 0.601 (+0.035*) | 0.586 (+0.020) | 0.610 (+0.045*) | 0.617 (+0.051*) | 0.648 (+0.083*) | 0.581 (+0.016) | 0.604 (+0.039*) | 0.637 (+0.072*) | 0.622 (+0.056*) | 0.606 (+0.041) |
| 64 | 1 | 17 | 0.656 | 0.558 | 0.628 (+0.070*) | 0.632 (+0.073*) | 0.629 (+0.070*) |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| 16 | 2 | 17 | 0.656 | 0.558 | 0.607 (+0.049*) | 0.623 (+0.064*) | 0.609 (+0.051*) | 0.567 (+0.009) | 0.622 (+0.063) | 0.583 (+0.025) | 0.645 (+0.087*) | 0.583 (+0.024) | 0.642 (+0.084*) | 0.585 (+0.027*) | 0.595 (+0.036) | 0.620 (+0.062*) | 0.616 (+0.058*) | 0.652 (+0.093*) | 0.568 (+0.010) | 0.586 (+0.027*) | 0.619 (+0.061*) | 0.602 (+0.043) | 0.593 (+0.035) |
| 16 | 0.5 | 17 | 0.656 | 0.552 | 0.618 (+0.065*) | 0.624 (+0.072*) | 0.618 (+0.066*) |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |

## Unmoved development splits

Each candidate against Ours, single model (seed 0), frozen inference + prefix calibration + RMS over channels; `changed` counts the series whose result differs at all.

| Split | Series | Base entry | Candidate | Mean | Difference | 95% CI | p | Changed | Wins / losses (beyond 0.01) |
|---|---|---|---|---|---|---|---|---|---|
| U/tuning | 48 | 0.657 | Single model + alignment (gate 3 sd, offset) | 0.658 | +0.0006 | +0.0000 to +0.0017 | 0.3173 | 1 | 1 / 0 |
| U/tuning | 48 | 0.657 | Single model + alignment (gate 3 sd, offset and spread) | 0.658 | +0.0006 | +0.0000 to +0.0017 | 0.3173 | 1 | 1 / 0 |
| U/tuning | 48 | 0.657 | Single model + alignment (gate 8 sd, offset) | 0.658 | +0.0006 | +0.0000 to +0.0017 | 0.3173 | 1 | 1 / 0 |
| U/tuning | 48 | 0.657 | P17a: prior with operating-point gaps, frozen inference | 0.628 | -0.0293 | -0.0609 to -0.0012 | 0.1154 | 41 | 9 / 18 |
| U/tuning | 48 | 0.657 | P17a + alignment | 0.628 | -0.0295 | -0.0611 to -0.0014 | 0.1124 | 41 | 9 / 18 |
| U/tuning | 48 | 0.657 | P17b: gaps in the prior + self-scaled query view, frozen inference | 0.637 | -0.0203 | -0.0432 to +0.0014 | 0.0543 | 41 | 10 / 19 |
| U/tuning | 48 | 0.657 | P17b + alignment | 0.637 | -0.0202 | -0.0431 to +0.0016 | 0.0560 | 41 | 10 / 19 |
| U/tuning | 48 | 0.657 | P17c: self-scaled query view only, frozen inference | 0.655 | -0.0020 | -0.0256 to +0.0212 | 0.7368 | 40 | 13 / 15 |
| U/tuning | 48 | 0.657 | P17c + alignment | 0.656 | -0.0013 | -0.0249 to +0.0218 | 0.7984 | 40 | 13 / 15 |
| U/tuning | 48 | 0.657 | Single model, no query window across the prefix boundary | 0.655 | -0.0026 | -0.0102 to +0.0029 | 0.9090 | 26 | 7 / 5 |
| U/tuning | 48 | 0.657 | P17a, no query window across the prefix boundary | 0.634 | -0.0231 | -0.0619 to +0.0126 | 0.1109 | 42 | 10 / 19 |
| U/tuning | 48 | 0.657 | P17b, no query window across the prefix boundary | 0.636 | -0.0212 | -0.0452 to +0.0013 | 0.0951 | 42 | 10 / 17 |
| U/tuning | 48 | 0.657 | P17c, no query window across the prefix boundary | 0.639 | -0.0189 | -0.0478 to +0.0086 | 0.1001 | 42 | 11 / 18 |
| U/tuning | 48 | 0.657 | P17b + alignment, no query window across the prefix boundary | 0.637 | -0.0210 | -0.0449 to +0.0014 | 0.0976 | 42 | 10 / 17 |
| U/tuning | 48 | 0.657 | Single model, prefix and later data scored apart | 0.654 | -0.0038 | -0.0116 to +0.0018 | 0.6026 | 26 | 7 / 8 |
| U/tuning | 48 | 0.657 | Post-hoc variant: single model, prefix and later data scored apart + alignment | 0.654 | -0.0031 | -0.0108 to +0.0025 | 0.9494 | 26 | 7 / 7 |
| U/tuning | 48 | 0.657 | Single model, prefix and later data scored apart + alignment + cross-channel views | 0.654 | -0.0031 | -0.0108 to +0.0025 | 0.9494 | 26 | 7 / 7 |
| U/tuning | 48 | 0.657 | Single model, prefix and later data scored apart + cross-channel views | 0.654 | -0.0038 | -0.0116 to +0.0018 | 0.6026 | 26 | 7 / 8 |
| U/spare | 472 | 0.721 | Single model + alignment (gate 3 sd, offset) | 0.721 | +0.0000 | +0.0000 to +0.0000 | 1.0000 | 0 | 0 / 0 |
| U/spare | 472 | 0.721 | Single model + alignment (gate 3 sd, offset and spread) | 0.721 | +0.0000 | +0.0000 to +0.0000 | 1.0000 | 0 | 0 / 0 |
| U/spare | 472 | 0.721 | Single model + alignment (gate 8 sd, offset) | 0.721 | +0.0000 | +0.0000 to +0.0000 | 1.0000 | 0 | 0 / 0 |
| U/spare | 472 | 0.721 | P17a: prior with operating-point gaps, frozen inference | 0.724 | +0.0032 | -0.0061 to +0.0131 | 0.5803 | 340 | 96 / 97 |
| U/spare | 472 | 0.721 | P17b: gaps in the prior + self-scaled query view, frozen inference | 0.720 | -0.0010 | -0.0111 to +0.0083 | 0.9599 | 328 | 92 / 94 |
| U/spare | 472 | 0.721 | P17c: self-scaled query view only, frozen inference | 0.722 | +0.0012 | -0.0057 to +0.0085 | 0.8878 | 332 | 103 / 86 |
| M/tuning | 20 | 0.684 | Single model + alignment (gate 3 sd, offset) | 0.688 | +0.0032 | -0.0000 to +0.0095 | 0.3980 | 7 | 1 / 0 |
| M/tuning | 20 | 0.684 | Single model + alignment (gate 3 sd, offset and spread) | 0.694 | +0.0098 | -0.0000 to +0.0293 | 0.0910 | 7 | 1 / 0 |
| M/tuning | 20 | 0.684 | Single model + alignment (gate 8 sd, offset) | 0.684 | +0.0000 | +0.0000 to +0.0000 | 0.1797 | 2 | 0 / 0 |
| M/tuning | 20 | 0.684 | P17a: prior with operating-point gaps, frozen inference | 0.701 | +0.0164 | -0.0316 to +0.0622 | 0.1140 | 20 | 9 / 4 |
| M/tuning | 20 | 0.684 | P17a + alignment | 0.704 | +0.0192 | -0.0290 to +0.0647 | 0.1054 | 20 | 9 / 4 |
| M/tuning | 20 | 0.684 | P17b: gaps in the prior + self-scaled query view, frozen inference | 0.723 | +0.0390 | +0.0101 to +0.0706 | 0.0696 | 20 | 10 / 5 |
| M/tuning | 20 | 0.684 | P17b + alignment | 0.724 | +0.0395 | +0.0105 to +0.0712 | 0.0583 | 20 | 10 / 5 |
| M/tuning | 20 | 0.684 | P17c: self-scaled query view only, frozen inference | 0.731 | +0.0471 | +0.0054 to +0.1000 | 0.0897 | 20 | 9 / 4 |
| M/tuning | 20 | 0.684 | P17c + alignment | 0.733 | +0.0490 | +0.0059 to +0.1028 | 0.0826 | 20 | 9 / 4 |
| M/tuning | 20 | 0.684 | Single model, no query window across the prefix boundary | 0.679 | -0.0049 | -0.0211 to +0.0071 | 0.1359 | 17 | 5 / 2 |
| M/tuning | 20 | 0.684 | P17a, no query window across the prefix boundary | 0.691 | +0.0064 | -0.0402 to +0.0509 | 0.4091 | 20 | 8 / 4 |
| M/tuning | 20 | 0.684 | P17b, no query window across the prefix boundary | 0.724 | +0.0398 | +0.0128 to +0.0706 | 0.0484 | 20 | 11 / 5 |
| M/tuning | 20 | 0.684 | P17c, no query window across the prefix boundary | 0.733 | +0.0483 | +0.0077 to +0.1002 | 0.0759 | 20 | 9 / 5 |
| M/tuning | 20 | 0.684 | P17b + alignment, no query window across the prefix boundary | 0.725 | +0.0402 | +0.0133 to +0.0707 | 0.0441 | 20 | 11 / 5 |
| M/tuning | 20 | 0.684 | Single model + cross-channel residual views (ridge 0.01) | 0.701 | +0.0168 | -0.0084 to +0.0469 | 0.0303 | 14 | 7 / 1 |
| M/tuning | 20 | 0.684 | Single model + cross-channel residual views (ridge 0.1) | 0.698 | +0.0140 | -0.0108 to +0.0427 | 0.1578 | 14 | 8 / 2 |
| M/tuning | 20 | 0.684 | Single model + cross-channel residual views (ridge 1.0) | 0.696 | +0.0117 | -0.0066 to +0.0325 | 0.0413 | 14 | 7 / 1 |
| M/tuning | 20 | 0.684 | Single model, prefix and later data scored apart | 0.675 | -0.0098 | -0.0276 to +0.0049 | 0.4348 | 17 | 5 / 3 |
| M/tuning | 20 | 0.684 | Post-hoc variant: single model, prefix and later data scored apart + alignment | 0.685 | +0.0011 | -0.0241 to +0.0306 | 0.3088 | 17 | 5 / 3 |
| M/tuning | 20 | 0.684 | Single model, prefix and later data scored apart + alignment + cross-channel views | 0.685 | +0.0009 | -0.0399 to +0.0467 | 0.5862 | 17 | 8 / 4 |
| M/tuning | 20 | 0.684 | Single model, prefix and later data scored apart + cross-channel views | 0.680 | -0.0039 | -0.0419 to +0.0348 | 0.5862 | 17 | 8 / 4 |
