# grid_search.py
import numpy as np

x = np.array([1, 2, 3, 4, 5, 6], dtype=float)
y = np.array([35, 45, 48, 62, 68, 79], dtype=float)


def loss(w, b):
    """Mean squared error of the line y = w*x + b."""
    predictions = w * x + b
    return float(np.mean((predictions - y) ** 2))


best_loss, best_w, best_b = float("inf"), None, None
for w in np.arange(0, 15.01, 0.5):
    for b in np.arange(0, 40.01, 0.5):
        current = loss(w, b)
        if current < best_loss:
            best_loss, best_w, best_b = current, w, b

print(f"best in grid: w={best_w}, b={best_b}, loss={best_loss:.2f}")
