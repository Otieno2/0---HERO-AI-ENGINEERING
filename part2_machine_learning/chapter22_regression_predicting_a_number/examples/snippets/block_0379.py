# regressor/metrics.py
from __future__ import annotations

import numpy as np
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score


def scores(y_true, y_pred) -> dict[str, float]:
    """Three regression metrics, computed from scratch each time."""
    return {
        "MAE": float(mean_absolute_error(y_true, y_pred)),
        "RMSE": float(np.sqrt(mean_squared_error(y_true, y_pred))),
        "R2": float(r2_score(y_true, y_pred)),
    }


def beats_baseline(model_scores: dict, baseline_scores: dict, metric: str = "MAE") -> bool:
    """True when the model improves on the baseline by more than 1%."""
    model_value = model_scores[metric]
    baseline_value = baseline_scores[metric]
    lower_is_better = metric in {"MAE", "RMSE"}
    if lower_is_better:
        return model_value < baseline_value * 0.99
    return model_value > baseline_value + 0.01
