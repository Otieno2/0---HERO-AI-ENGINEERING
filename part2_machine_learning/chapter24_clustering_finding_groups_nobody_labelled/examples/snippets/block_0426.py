# segmenter/stability.py
from __future__ import annotations

from itertools import combinations

import numpy as np
from sklearn.cluster import KMeans
from sklearn.metrics import adjusted_rand_score


def mean_ari(X, k: int, seeds=range(10)) -> float:
    """Average agreement between independent runs at the same k."""
    labellings = [KMeans(n_clusters=k, n_init=10, random_state=s).fit_predict(X) for s in seeds]
    scores = [adjusted_rand_score(a, b) for a, b in combinations(labellings, 2)]
    return float(np.mean(scores)) if scores else 1.0
