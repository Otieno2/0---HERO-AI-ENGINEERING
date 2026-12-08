def close(a, b, tolerance=1e-9):
    return abs(a - b) < tolerance

print(close(0.1 + 0.2, 0.3))   # True
