<!-- Rendered from leaderboard_U_eval_test.json; regenerate, do not edit. -->

# TSB-AD-U eval split (350 series, region: test)

Mean VUS-PR with 95% bootstrap interval over series; average rank over the 349 series shared by the detectors that cover the split. F1-family columns are oracle maxima over thresholds.

| Detector | n | VUS-PR | 95% CI | Avg rank | AUC-PR | VUS-ROC | AUC-ROC | Standard-F1 | PA-F1 |
|---|---|---|---|---|---|---|---|---|---|
| Time-RCD (zero-shot) | 349/350 | 0.516 | 0.478–0.551 | 1.00 | 0.497 | 0.868 | 0.843 | 0.541 | 0.784 |

## Reproduction check against TSB-AD's published per-series VUS-PR

| Detector | n | Ours | Published | Mean abs diff | Max abs diff | Pearson r |
|---|---|---|---|---|---|---|
| Time-RCD (zero-shot) | 349 | 0.516 | 0.524 | 0.011 | 0.661 | 0.986 |

## Cost (detector run only, this machine)

| Detector | Total s | Mean s per series | Points per s | Peak GPU MB | Parallel workers |
|---|---|---|---|---|---|
| Time-RCD (zero-shot) | 247.6 | 0.71 | 63492 | 4057 | [1] |
