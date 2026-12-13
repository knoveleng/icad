# formal

Lean 4 formalisation of the theory appendix of *Normal Is Relative*. It uses Lean 4.37.0-rc2 and
Mathlib. The development builds without `sorry`, and every theorem depends only on Lean's three
standard classical axioms.

```bash
cd formal
lake exe cache get     # Mathlib build cache
lake build
```

| File | Result |
|---|---|
| `Formal/CrossEntropy.lean` | the trained model's output is the labelling posterior; averaging models does not increase the loss |
| `Formal/Normalisation.lean` | invariance of the reference-scaled normalisation under affine changes; the asinh squash |
| `Formal/MinReferences.lean` | minimum over reference draws (the two union bounds) |
| `Formal/Calibration.lean` | false-alarm rate after per-channel calibration on the prefix |
| `Formal/Channels.lean` | the root mean square over channels dilutes a one-channel anomaly less than the mean |
| `Formal/Coverage.lean` | coverage of anomaly lengths by the six resolutions |
| `Formal/Prefix.lean` | giving prefix points the minimum score |
| `Formal/Join.lean` | windows crossing a join: the theorem and its two corollaries (contaminated resolutions, score against time since the join) |
| `Formal/Tiling.lean` | tiling the two sides of the join separately: no crossing window, every position covered |
| `Formal/Alignment.lean` | alignment undoes an affine change of operating point |
| `Formal/Ridge.lean` | leave-one-out ridge residuals from one inverse (cross-channel views) |

