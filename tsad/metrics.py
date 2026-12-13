"""Detection metrics, computed with TSB-AD's reference implementation exactly as its get_metrics does.

`include` selects which are computed: the range-based F1 and affiliation F1 take minutes on long series (a
threshold sweep each), so pilots leave them out and paper-grade evaluation turns them on.
"""
from TSB_AD.evaluation.basic_metrics import basic_metricor, generate_curve

# name -> function(grader, labels, score). F1-family metrics take the oracle maximum over thresholds.
THRESHOLD_FREE = {
    "AUC-PR": lambda g, y, s: g.metric_PR(y, s),
    "AUC-ROC": lambda g, y, s: g.metric_ROC(y, s),
}
ORACLE_F1 = {
    "Standard-F1": lambda g, y, s: g.metric_PointF1(y, s),
    "PA-F1": lambda g, y, s: g.metric_PointF1PA(y, s),
    "Event-based-F1": lambda g, y, s: g.metric_EventF1PA(y, s),
    "R-based-F1": lambda g, y, s: g.metric_RF1(y, s),
    "Affiliation-F": lambda g, y, s: g.metric_Affiliation(y, s),
}
VUS = ("VUS-PR", "VUS-ROC")
ALL = (*THRESHOLD_FREE, *VUS, *ORACLE_F1)


def compute(score, labels, sliding_window: int, include: list[str], vus: dict) -> dict[str, float]:
    unknown = set(include) - set(ALL)
    if unknown:
        raise ValueError(f"unknown metrics {unknown}; available: {ALL}")
    grader, out = basic_metricor(), {}
    for name, fn in {**THRESHOLD_FREE, **ORACLE_F1}.items():
        if name in include:
            out[name] = float(fn(grader, labels, score))
    if set(VUS) & set(include):
        *_, vus_roc, vus_pr = generate_curve(labels.astype(int), score, sliding_window, vus["version"], vus["thre"])
        out.update({k: float(v) for k, v in (("VUS-PR", vus_pr), ("VUS-ROC", vus_roc)) if k in include})
    return out
