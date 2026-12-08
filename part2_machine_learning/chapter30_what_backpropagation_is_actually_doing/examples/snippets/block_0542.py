"""gradlab.py — check gradients, then watch them vanish."""
import torch
import torch.nn as nn


def hand_vs_auto():
    """The 1-1-1 network from section 5.2, three ways."""
    x, w1, b1, w2, b2, target = 1.0, 2.0, -1.0, 3.0, -2.0, 1.0

    def forward(w1v, w2v):
        # Float64 keeps the small finite-difference changes measurable.
        a1 = torch.sigmoid(torch.tensor(w1v * x + b1, dtype=torch.float64))
        a2 = torch.sigmoid(w2v * a1 + torch.tensor(b2, dtype=torch.float64))
        return 0.5 * (a2 - target) ** 2

    W1 = torch.tensor([w1], dtype=torch.float64, requires_grad=True)
    W2 = torch.tensor([w2], dtype=torch.float64, requires_grad=True)
    a1 = torch.sigmoid(W1 * x + b1)
    a2 = torch.sigmoid(W2 * a1 + b2)
    (0.5 * (a2 - target) ** 2).sum().backward()

    eps = 1e-6
    num_w1 = (forward(w1 + eps, w2) - forward(w1 - eps, w2)) / (2 * eps)
    num_w2 = (forward(w1, w2 + eps) - forward(w1, w2 - eps)) / (2 * eps)
    print(f"autograd  dW1 {W1.grad.item():+.6f}  dW2 {W2.grad.item():+.6f}")
    print(f"numeric   dW1 {num_w1.item():+.6f}  dW2 {num_w2.item():+.6f}")


def vanish(act, depth=8, width=16):
    torch.manual_seed(0)
    layers, d = [], 2
    for _ in range(depth):
        layers += [nn.Linear(d, width), act()]
        d = width
    layers.append(nn.Linear(d, 1))
    net = nn.Sequential(*layers)
    ((net(torch.randn(64, 2)) - torch.randn(64, 1)) ** 2).mean().backward()
    norms = [p.grad.norm().item() for n, p in net.named_parameters() if n.endswith("weight")]
    print(f"{act.__name__:<8} first {norms[0]:.2e}  last {norms[-1]:.2e}  "
          f"ratio {norms[-1] / norms[0]:.1e}")


if __name__ == "__main__":
    hand_vs_auto()
    for act in (nn.Sigmoid, nn.Tanh, nn.ReLU):
        vanish(act)
