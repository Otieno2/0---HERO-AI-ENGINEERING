# mltoolkit/core/baselines.py
from __future__ import annotations

import numpy as np


def mean_predictions(y_train, n: int) -> np.ndarray:
    """The dumb regression baseline: predict the training mean."""
    return np.full(n, float(np.mean(y_train)))


def majority_predictions(y_train, n: int) -> np.ndarray:
    """The dumb classification baseline: predict the most common class."""
    values, counts = np.unique(y_train, return_counts=True)
    return np.full(n, values[int(np.argmax(counts))])
