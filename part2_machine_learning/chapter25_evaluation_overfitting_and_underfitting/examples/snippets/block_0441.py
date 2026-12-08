# evalkit/harness.py
from __future__ import annotations

import numpy as np
from sklearn.dummy import DummyRegressor, DummyClassifier
from sklearn.model_selection import KFold, cross_validate


def compare(candidates: dict, X, y, task: str = "regression",
            cv: int = 5, seed: int = 0) -> list[dict]:
    """Evaluate every candidate plus the appropriate baseline on identical folds."""
    if task == "regression":
        baseline = DummyRegressor(strategy="mean")
        scoring = {"mae": "neg_mean_absolute_error",
                   "rmse": "neg_root_mean_squared_error",
                   "r2": "r2"}
    else:
        baseline = DummyClassifier(strategy="most_frequent")
        scoring = {"accuracy": "accuracy", "f1": "f1_macro"}

    kf = KFold(n_splits=cv, shuffle=True, random_state=seed)
    scores = cross_validate(baseline, X, y, cv=kf, scoring=scoring)

    rows = []
    for name, model in [("BASELINE", baseline), *candidates.items()]:
        result = scores if name == "BASELINE" else cross_validate(
            model, X, y, cv=kf, scoring=scoring
        )
        row = {"model": name}
        for metric in scoring:
            values = result[f"test_{metric}"]
            row[metric] = round(float(np.mean(values)), 3)
            row[f"{metric}_sd"] = round(float(np.std(values)), 3)
        rows.append(row)
    return rows
