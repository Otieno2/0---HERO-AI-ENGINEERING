# mltoolkit/core/split.py
from __future__ import annotations

import numpy as np
from sklearn.model_selection import train_test_split


def split_once(X, y, test_size: float = 0.25, seed: int = 0,
               stratify: bool = False) -> dict:
    """One split, one seed, one place. Everything downstream shares it."""
    strat = y if stratify else None
    X_tr, X_te, y_tr, y_te = train_test_split(
        X, y, test_size=test_size, random_state=seed, stratify=strat
    )
    return {
        "X_train": X_tr, "X_test": X_te,
        "y_train": y_tr, "y_test": y_te,
        "n_train": len(X_tr), "n_test": len(X_te), "seed": seed,
    }
