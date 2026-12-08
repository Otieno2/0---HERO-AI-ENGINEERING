"""Watch a brute-force search for the best line."""
import numpy as np

x = np.array([1, 2, 3, 4, 5, 6], dtype=float)
y = np.array([35, 45, 48, 62, 68, 79], dtype=float)


def loss(w: float, b: float) -> float:
    return float(np.mean((w * x + b - y) ** 2))


def coarse_search(step: float):
    best = (float("inf"), None, None)
    trials = 0
    for w in np.arange(0, 15 + 1e-9, step):
        for b in np.arange(0, 40 + 1e-9, step):
            trials += 1
            value = loss(w, b)
            if value < best[0]:
                best = (value, float(w), float(b))
    return best, trials


for step in (2.0, 1.0, 0.5, 0.1):
    (value, w, b), trials = coarse_search(step)
    print(f"step {step:<4} trials {trials:>6}  w={w:>5.1f} b={b:>5.1f} loss={value:>7.3f}")
