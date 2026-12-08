# triage/threshold.py
from __future__ import annotations

import numpy as np
from sklearn.metrics import confusion_matrix


def cost(y_true, y_pred, cost_miss: float = 20.0, cost_alarm: float = 1.0,
         positive: int = 0) -> float:
    """Total cost, given the label code of the class you care about."""
    cm = confusion_matrix(y_true, y_pred, labels=[0, 1])
    if positive == 0:
        misses, alarms = cm[0, 1], cm[1, 0]
    else:
        misses, alarms = cm[1, 0], cm[0, 1]
    return float(misses * cost_miss + alarms * cost_alarm)


def best_threshold(y_val, proba_positive, cost_miss: float = 20.0,
                   cost_alarm: float = 1.0, positive: int = 0,
                   grid: int = 99) -> tuple[float, float]:
    """Pick the threshold minimising expected cost on VALIDATION data only."""
    if len(y_val) != len(proba_positive):
        raise ValueError("y_val and scores must be the same length")
    best = (0.5, float("inf"))
    for thr in np.linspace(0.01, 0.99, grid):
        predictions = (proba_positive >= thr).astype(int)
        current = cost(y_val, predictions, cost_miss, cost_alarm, positive)
        if current < best[1]:
            best = (float(thr), current)
    return best
