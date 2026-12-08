# dataprep/split.py
from __future__ import annotations

import pandas as pd
from sklearn.model_selection import train_test_split


def split_frame(df: pd.DataFrame, target: str, seed: int = 42,
                test_size: float = 0.2, val_size: float = 0.2,
                stratify: bool = True) -> dict[str, pd.DataFrame]:
    """Split into train/val/test. Sizes are Fractions OF THE WHOLE."""
    if not 0 < test_size < 1 or not 0 < val_size < 1:
        raise ValueError("test_size and val_size must be in (0, 1)")
    if test_size + val_size >= 1:
        raise ValueError("test_size + val_size must be < 1")

    strat = df[target] if stratify else None
    train, rest = train_test_split(
        df, test_size=test_size + val_size, random_state=seed, stratify=strat
    )
    strat_rest = rest[target] if stratify else None
    relative_val = val_size / (test_size + val_size)
    val, test = train_test_split(
        rest, test_size=1 - relative_val, random_state=seed, stratify=strat_rest
    )
    assert len(train) + len(val) + len(test) == len(df), "rows were lost"
    return {"train": train, "val": val, "test": test}
