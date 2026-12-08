"""moonslab.py — a small, honest sweep."""
from __future__ import annotations

import statistics

import torch
import torch.nn as nn
from sklearn.datasets import make_moons
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler


def build(hidden: list[int], activation=nn.Tanh) -> nn.Module:
    layers: list[nn.Module] = []
    width = 2
    for h in hidden:
        layers += [nn.Linear(width, h), activation()]
        width = h
    layers.append(nn.Linear(width, 1))
    return nn.Sequential(*layers)


def run(hidden: list[int], seed: int, epochs: int = 300, lr: float = 0.03) -> dict:
    torch.manual_seed(seed)
    X, y = make_moons(n_samples=400, noise=0.20, random_state=seed)
    X_tr, X_te, y_tr, y_te = train_test_split(
        X, y, test_size=0.25, random_state=seed, stratify=y
    )
    scaler = StandardScaler().fit(X_tr)
    Xtr = torch.tensor(scaler.transform(X_tr), dtype=torch.float32)
    Xte = torch.tensor(scaler.transform(X_te), dtype=torch.float32)
    ytr = torch.tensor(y_tr, dtype=torch.float32).unsqueeze(1)
    yte = torch.tensor(y_te, dtype=torch.float32).unsqueeze(1)

    model = build(hidden)
    opt = torch.optim.Adam(model.parameters(), lr=lr)
    loss_fn = nn.BCEWithLogitsLoss()

    for _ in range(epochs):
        model.train()
        opt.zero_grad()
        loss = loss_fn(model(Xtr), ytr)
        loss.backward()
        opt.step()

    model.eval()
    with torch.no_grad():
        train_acc = ((torch.sigmoid(model(Xtr)) > 0.5).float() == ytr).float().mean().item()
        test_acc = ((torch.sigmoid(model(Xte)) > 0.5).float() == yte).float().mean().item()

    return {
        "hidden": hidden,
        "params": sum(p.numel() for p in model.parameters()),
        "loss": float(loss.item()),
        "train_acc": float(train_acc),
        "test_acc": float(test_acc),
    }


if __name__ == "__main__":
    results = []
    for hidden in ([], [4], [16], [16, 16], [64, 64]):
        runs = [run(hidden, seed) for seed in range(5)]
        results.append({
            "config": str(hidden) if hidden else "linear",
            "params": runs[0]["params"],
            "loss": round(statistics.mean(r["loss"] for r in runs), 4),
            "train": round(statistics.mean(r["train_acc"] for r in runs), 3),
            "test": round(statistics.mean(r["test_acc"] for r in runs), 3),
            "test_sd": round(statistics.pstdev([r["test_acc"] for r in runs]), 3),
        })

    print(f"{'config':<12}{'params':>7}{'loss':>9}{'train':>8}{'test':>8}{'sd':>8}")
    for r in results:
        print(f"{r['config']:<12}{r['params']:>7}{r['loss']:>9.4f}"
              f"{r['train']:>8.3f}{r['test']:>8.3f}{r['test_sd']:>8.3f}")
