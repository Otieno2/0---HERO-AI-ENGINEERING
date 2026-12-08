# mltoolkit/adapters/datasets.py
from __future__ import annotations

from sklearn.datasets import load_breast_cancer, load_diabetes, make_blobs


def load_regression():
    data = load_diabetes()
    return {
        "X": data.data, "y": data.target,
        "feature_names": list(data.feature_names),
        "task": "regression",
        "source": "sklearn.datasets.load_diabetes (bundled, offline)",
    }


def load_classification():
    data = load_breast_cancer()
    return {
        "X": data.data, "y": data.target,
        "feature_names": list(data.feature_names),
        "class_names": list(data.target_names),
        "positive": 0,                     # 0 == malignant, per target_names
        "task": "classification",
        "source": "sklearn.datasets.load_breast_cancer (bundled, offline)",
    }


def load_clustering(n_samples: int = 300, centers: int = 3, seed: int = 0):
    X, y_true = make_blobs(n_samples=n_samples, centers=centers,
                           cluster_std=1.0, random_state=seed)
    return {
        "X": X, "y_true": y_true,
        "task": "clustering",
        "source": "sklearn.datasets.make_blobs (generated, offline)",
    }
