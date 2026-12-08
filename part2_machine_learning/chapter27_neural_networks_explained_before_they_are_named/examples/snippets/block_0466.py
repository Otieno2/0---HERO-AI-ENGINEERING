def step(z):
    return int(z >= 0)          # 1 if the weighted sum is non-negative


def unit(x1, x2, w1, w2, b):
    return step(w1 * x1 + w2 * x2 + b)
