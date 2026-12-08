import numpy as np

def sig(z):
    return 1 / (1 + np.exp(-z))


def loss_221(p, X, y):
    W1, b1, w2, b2 = p[:4].reshape(2, 2), p[4:6], p[6:8], p[8]
    hidden = sig(X @ W1 + b1)
    out = sig(hidden @ w2 + b2).ravel()
    return float(np.mean((out - y) ** 2)), out


X = np.array([[0, 0], [0, 1], [1, 0], [1, 1]], float)
y = np.array([0, 1, 1, 0], float)
rng = np.random.default_rng(0)

best = (9.0, None)
for _ in range(20_000):
    p = rng.uniform(-6, 6, 9)
    value, _ = loss_221(p, X, y)
    if value < best[0]:
        best = (value, p)

print("best loss in 20,000 tries:", round(best[0], 4))
print("outputs:", loss_221(best[1], X, y)[1].round(3).tolist())
