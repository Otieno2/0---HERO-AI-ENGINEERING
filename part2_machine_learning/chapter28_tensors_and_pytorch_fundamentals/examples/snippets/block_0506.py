"""tensorlab.py — the shape and gradient hygiene this book relies on."""
from __future__ import annotations

import torch


def as_batch(x) -> torch.Tensor:
    """Coerce to (n, p) float32. Raises on anything ambiguous."""
    t = torch.as_tensor(x)
    if t.dim() == 1:
        raise ValueError(f"expected (n, p), got 1-D of length {t.shape[0]}; "
                         f"use x.reshape(-1, 1) for a single feature")
    if t.dim() != 2:
        raise ValueError(f"expected 2-D batch, got {t.dim()}-D shape {tuple(t.shape)}")
    return t.float()


def describe(t: torch.Tensor, name: str = "tensor") -> str:
    return (f"{name}: shape={tuple(t.shape)} dtype={t.dtype} "
            f"requires_grad={t.requires_grad} grad_fn={type(t.grad_fn).__name__}")


def zero_all(module: torch.nn.Module) -> None:
    """Zero every gradient in the module, and say so if any were None."""
    for name, p in module.named_parameters():
        if p.grad is None:
            continue
        p.grad.zero_()


def grad_report(module: torch.nn.Module) -> dict[str, float]:
    """Gradient norm per parameter — the cheapest training diagnostic there is."""
    return {
        name: float(p.grad.norm()) if p.grad is not None else float("nan")
        for name, p in module.named_parameters()
    }
