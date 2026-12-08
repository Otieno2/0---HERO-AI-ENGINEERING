# mltoolkit/core/metrics.py
from __future__ import annotations

import numpy as np
from sklearn.metrics import (accuracy_score, f1_score, mean_absolute_error,
                            mean_squared_error, r2_score)


def rmse(y_true, y_pred) -> float:
    """Root mean squared error. Computed explicitly: version-proof."""
    return float(np.sqrt(mean_squared_error(y_true, y_pred)))


def regression_scores(y_true, y_pred) -> dict[str, float]:
    return {
        "mae": float(mean_absolute_error(y_true, y_pred)),
        "rmse": rmse(y_true, y_pred),
        "r2": float(r2_score(y_true, y_pred)),
    }


def classification_scores(y_true, y_pred, positive: int = 0) -> dict[str, float]:
    """Metrics that matter, with the class of interest named explicitly."""
    tp = int(((y_true == positive) & (y_pred == positive)).sum())
    fn = int(((y_true == positive) & (y_pred != positive)).sum())
    fp = int(((y_true != positive) & (y_pred == positive)).sum())
    recall = tp / (tp + fn) if (tp + fn) else 0.0
    precision = tp / (tp + fp) if (tp + fp) else 0.0
    return {
        "accuracy": float(accuracy_score(y_true, y_pred)),
        "recall_positive": float(recall),
        "precision_positive": float(precision),
        "f1_macro": float(f1_score(y_true, y_pred, average="macro")),
    }
