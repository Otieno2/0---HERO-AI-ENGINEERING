# dataprep/audit.py
from __future__ import annotations

import pandas as pd


def describe_table(df: pd.DataFrame) -> dict:
    """Facts a modeller needs before touching the data."""
    missing = df.isna().sum()
    return {
        "rows": int(len(df)),
        "columns": int(df.shape[1]),
        "missing": {c: int(missing[c]) for c in df.columns if missing[c]},
        "duplicate_rows": int(df.duplicated().sum()),
        "dtypes": {c: str(t) for c, t in df.dtypes.items()},
        "numeric_ranges": {
            c: (float(df[c].min()), float(df[c].max()))
            for c in df.select_dtypes("number").columns
        },
        "high_cardinality": {
            c: int(df[c].nunique())
            for c in df.select_dtypes(exclude="number").columns
            if df[c].nunique() > 20
        },
    }
