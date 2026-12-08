"""rule_finder.py — fit a line to a two-column CSV, honestly.

Usage:
    python rule_finder.py data/study.csv --report report.txt
"""
from __future__ import annotations

import argparse
import csv
from pathlib import Path

import numpy as np
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error, r2_score


def load_xy(path: Path) -> tuple[np.ndarray, np.ndarray]:
    """Read a CSV whose first two columns are the feature and the target."""
    xs, ys = [], []
    with open(path, encoding="utf-8", newline="") as f:
        reader = csv.reader(f)
        next(reader, None)                    # discard the header row
        for line_no, row in enumerate(reader, start=2):
            if len(row) < 2 or not row[0].strip():
                continue                      # tolerate blank rows
            try:
                xs.append(float(row[0]))
                ys.append(float(row[1]))
            except ValueError as err:
                raise ValueError(f"{path}:{line_no}: expected two numbers, got {row}") from err
    if len(xs) < 2:
        raise ValueError(f"{path}: need at least 2 usable rows, found {len(xs)}")
    return np.array(xs), np.array(ys)


def mse(w: float, b: float, x: np.ndarray, y: np.ndarray) -> float:
    return float(np.mean((w * x + b - y) ** 2))


def grid_search(x: np.ndarray, y: np.ndarray, step: float):
    """Return (mse, w, b) for the best pair on a grid around the exact solution."""
    slope, intercept = np.polyfit(x, y, 1)
    best = (float("inf"), 0.0, 0.0)
    for w in np.arange(slope - 5, slope + 5 + step, step):
        for b in np.arange(intercept - 5, intercept + 5 + step, step):
            value = mse(float(w), float(b), x, y)
            if value < best[0]:
                best = (value, float(w), float(b))
    return best


def build_report(x: np.ndarray, y: np.ndarray, grid) -> str:
    grid_mse, grid_w, grid_b = grid
    model = LinearRegression().fit(x.reshape(-1, 1), y)
    predictions = model.predict(x.reshape(-1, 1))
    mean_mse = mse(0.0, float(y.mean()), x, y)
    return "\n".join([
        f"rows: {len(x)}",
        f"exact fit:       w={model.coef_[0]:.3f}  b={model.intercept_:.3f}  "
        f"mse={mse(model.coef_[0], model.intercept_, x, y):.3f}",
        f"grid fit:        w={grid_w:.3f}  b={grid_b:.3f}  mse={grid_mse:.3f}",
        f"baseline (mean): b={y.mean():.3f}  mse={mean_mse:.3f}",
        f"MAE: {mean_absolute_error(y, predictions):.3f}",
        f"R2 (training): {r2_score(y, predictions):.3f}",
        "",
        "NOTE: R2 above is a TRAINING score. It is not evidence of generalisation.",
    ])


def main() -> int:
    parser = argparse.ArgumentParser(description="Fit a line to a two-column CSV.")
    parser.add_argument("csv_path", type=Path)
    parser.add_argument("--report", type=Path, default=None)
    parser.add_argument("--step", type=float, default=0.1)
    args = parser.parse_args()

    x, y = load_xy(args.csv_path)
    text = build_report(x, y, grid_search(x, y, args.step))
    print(text)
    if args.report:
        args.report.write_text(text + "\n", encoding="utf-8")
        print(f"\nwritten: {args.report}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
