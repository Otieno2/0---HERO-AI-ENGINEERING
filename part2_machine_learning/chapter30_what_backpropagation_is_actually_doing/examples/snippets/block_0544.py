"""diagnose.py — read a training run instead of guessing."""
from __future__ import annotations

import math

import torch
import torch.nn as nn


def grad_report(model: nn.Module) -> list[tuple[str, float]]:
    """Gradient norm per parameter, plus a count of missing gradients."""
    rows = []
    for name, p in model.named_parameters():
        norm = float(p.grad.norm()) if p.grad is not None else float("nan")
        rows.append((name, norm))
    return rows


def layer_spread(model: nn.Module) -> float:
    """Ratio of the largest to the smallest nonzero weight-gradient norm."""
    norms = [n for _, n in grad_report(model) if n == n and n > 0]      # n == n filters nan
    if len(norms) < 2:
        return float("nan")
    return max(norms) / min(norms)


def verdict(losses: list[float], spread: float, grad_norms: list[float]) -> str:
    """One sentence, chosen by the evidence rather than by intuition."""
    if any(math.isnan(l) for l in losses):
        return "DIVERGED: a nan appeared — learning rate is the first suspect."
    if all(g == 0.0 for g in grad_norms):
        return "DISCONNECTED: every gradient is zero — check the forward pass and the loss."
    if len(losses) >= 3 and losses[-1] > losses[0]:
        return "UNSTABLE: loss rose overall — learning rate too high."
    if spread > 1e5:
        return "VANISHING: gradient magnitudes span five orders — change the activation."
    if losses and losses[-1] > 0.9 * losses[0]:
        return "NOT LEARNING: loss barely moved — try 10x the learning rate, then more capacity."
    if losses and losses[-1] < 0.2 * losses[0]:
        return "HEALTHY: loss fell by more than 80%."
    return "PARTIAL: some learning; compare against the baseline before tuning further."


if __name__ == "__main__":
    torch.manual_seed(0)
    net = nn.Sequential(nn.Linear(2, 16), nn.Sigmoid(),
                        nn.Linear(16, 16), nn.Sigmoid(), nn.Linear(16, 1))
    X = torch.randn(64, 2)
    y = torch.randn(64, 1)
    opt = torch.optim.SGD(net.parameters(), lr=1e-4)
    losses = []
    for _ in range(200):
        opt.zero_grad()
        loss = ((net(X) - y) ** 2).mean()
        loss.backward()
        opt.step()
        losses.append(loss.item())

    norms = [n for _, n in grad_report(net)]
    print(f"loss first {losses[0]:.4f} last {losses[-1]:.4f}")
    print(f"gradient spread {layer_spread(net):.1e}")
    print("verdict:", verdict(losses, layer_spread(net), norms))
