# regressor/train.py
from __future__ import annotations

import json
from pathlib import Path

import joblib
import numpy as np
from sklearn.datasets import load_diabetes
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler

from .metrics import beats_baseline, scores

OUT = Path("models")


def main() -> int:
    data = load_diabetes()
    X_train, X_test, y_train, y_test = train_test_split(
        data.data, data.target, test_size=0.2, random_state=0
    )

    pipeline = Pipeline([("scale", StandardScaler()), ("model", LinearRegression())])
    pipeline.fit(X_train, y_train)

    model_scores = scores(y_test, pipeline.predict(X_test))
    baseline = np.full(len(y_test), y_train.mean())
    baseline_scores = scores(y_test, baseline)

    OUT.mkdir(exist_ok=True)
    joblib.dump(pipeline, OUT / "clinic.joblib", compress=3)

    report = {
        "rows": {"train": len(X_train), "test": len(X_test)},
        "features": list(data.feature_names),
        "model": {k: round(v, 3) for k, v in model_scores.items()},
        "baseline": {k: round(v, 3) for k, v in baseline_scores.items()},
        "beats_baseline": beats_baseline(model_scores, baseline_scores),
    }
    (OUT / "report.json").write_text(json.dumps(report, indent=2), encoding="utf-8")
    print(json.dumps(report, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
