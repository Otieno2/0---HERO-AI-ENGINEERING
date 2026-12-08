"""gates.py — hand-wired logical gates, before any training."""
import itertools
import numpy as np


def step(z):
    return int(z >= 0)


def unit(x1, x2, w1, w2, b):
    return step(w1 * x1 + w2 * x2 + b)


GATES = {
    "AND":  (1, 1, -1.5),
    "OR":   (1, 1, -0.5),
    "NAND": (-1, -1, 1.5),
    "NOR":  (-1, -1, 0.5),
}

print("two-input gates")
for name, (w1, w2, b) in GATES.items():
    row = [unit(a, c, w1, w2, b) for a, c in itertools.product((0, 1), repeat=2)]
    print(f"  {name:<5} (w={w1},{w2} b={b:+.1f}) -> {row}")

print("\nXOR: one unit cannot, two units can")
for a, c in itertools.product((0, 1), repeat=2):
    h1 = unit(a, c, 1, 1, -1.5)          # AND
    h2 = unit(a, c, 1, 1, -0.5)          # OR
    out = step(1.0 * h2 - 1.0 * h1 - 0.5)
    print(f"  ({a},{c}) -> xor {out}   (hidden: and={h1} or={h2})")
