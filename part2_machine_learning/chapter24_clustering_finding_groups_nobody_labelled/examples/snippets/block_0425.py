# segmenter/profile.py
from __future__ import annotations

import pandas as pd


def profile(df: pd.DataFrame, labels, features: list[str]) -> pd.DataFrame:
    """Size and mean of each feature per cluster, plus the overall mean row."""
    work = df[features].copy()
    work["cluster"] = labels
    table = work.groupby("cluster")[features].mean().round(1)
    table.insert(0, "size", work.groupby("cluster").size())
    overall = work[features].mean().round(1).to_dict()
    overall["size"] = len(work)
    table.loc["all"] = overall
    return table
