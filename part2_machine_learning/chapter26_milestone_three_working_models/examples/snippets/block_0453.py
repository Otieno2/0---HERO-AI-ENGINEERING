# mltoolkit/adapters/models.py
from __future__ import annotations

from sklearn.ensemble import RandomForestClassifier
from sklearn.linear_model import LinearRegression, LogisticRegression, Ridge
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.tree import DecisionTreeClassifier


def regression_candidates() -> dict:
    return {
        "linear": LinearRegression(),
        "ridge_1": Ridge(alpha=1.0),
        "linear_scaled": make_pipeline(StandardScaler(), LinearRegression()),
    }


def classification_candidates() -> dict:
    return {
        "logreg": make_pipeline(StandardScaler(), LogisticRegression(max_iter=1000)),
        "tree_d2": DecisionTreeClassifier(max_depth=2, random_state=0),
        "forest": RandomForestClassifier(n_estimators=200, random_state=0),
    }
