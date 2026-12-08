# mltoolkit/tasks/regress.py
from __future__ import annotations

import numpy as np
from sklearn.model_selection import KFold, cross_validate

from ..adapters.datasets import load_regression
from ..adapters.models import regression_candidates
from ..core.baselines import mean_predictions
from ..core.metrics import regression_scores
from ..core.split import split_once

SCORING = {
    "mae": "neg_mean_absolute_error",
    "rmse": "neg_root_mean_squared_error",
    "r2": "r2",
}


def _to_positive(d: dict) -> dict:
    """cross_validate negates error metrics; undo that once, here."""
    return {k.replace("test_", ""): float(np.mean(v)) for k, v in d.items()
            if k.startswith("test_")}


def run(seed: int = 0, cv: int = 5) -> dict:
    data = load_regression()
    split = split_once(data["X"], data["y"], test_size=0.25, seed=seed)

    candidates = {"BASELINE": "mean", **regression_candidates()}
    kf = KFold(n_splits=cv, shuffle=True, random_state=seed)
    rows = []

    for name, model in candidates.items():
        if model == "mean":
            y_train, y_test = split["y_train"], split["y_test"]
            baseline_pred = mean_predictions(y_train, len(y_test))
            held_out = regression_scores(y_test, baseline_pred)
            rows.append({"model": name, "cv": {"mae": 0.0, "rmse": 0.0, "r2": 0.0},
                         "cv_sd": {"mae": 0.0, "rmse": 0.0, "r2": 0.0},
                         "held_out": held_out})
            continue

        result = cross_validate(model, split["X_train"], split["y_train"],
                                cv=kf, scoring=SCORING)
        cv_scores = _to_positive(result)
        for key in ("mae", "rmse"):
            cv_scores[key] = abs(cv_scores[key])
        cv_sd = {k.replace("test_", ""): float(np.std(v))
                 for k, v in result.items() if k.startswith("test_")}
        model.fit(split["X_train"], split["y_train"])
        held_out = regression_scores(split["y_test"], model.predict(split["X_test"]))
        rows.append({"model": name, "cv": cv_scores, "cv_sd": cv_sd,
                     "held_out": held_out})

    return {
        "task": "regression",
        "source": data["source"],
        "n_train": split["n_train"], "n_test": split["n_test"],
        "seed": seed, "cv": cv, "rows": rows,
        "features": data["feature_names"],
    }
