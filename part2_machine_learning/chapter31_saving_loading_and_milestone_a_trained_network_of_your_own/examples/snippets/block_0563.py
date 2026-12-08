"""digitlab/train.py — the whole pipeline in one readable file."""
from __future__ import annotations

import json
import time
from pathlib import Path

import joblib
import numpy as np
import torch
import torch.nn as nn
from sklearn.datasets import load_digits
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler

OUT = Path("models")


def main(seed: int = 0, epochs: int = 30, batch_size: int = 64, lr: float = 1e-3) -> dict:
    torch.manual_seed(seed)
    data = load_digits()
    X_train, X_test, y_train, y_test = train_test_split(
        data.data, data.target, test_size=0.2, random_state=seed, stratify=data.target
    )
    scaler = StandardScaler().fit(X_train)

    Xtr = torch.tensor(scaler.transform(X_train), dtype=torch.float32)
    Xte = torch.tensor(scaler.transform(X_test), dtype=torch.float32)
    ytr = torch.tensor(y_train)
    yte = torch.tensor(y_test)

    model = nn.Sequential(nn.Linear(64, 64), nn.ReLU(), nn.Linear(64, 10))
    optimizer = torch.optim.Adam(model.parameters(), lr=lr)
    loss_fn = nn.CrossEntropyLoss()

    loader = torch.utils.data.DataLoader(
        torch.utils.data.TensorDataset(Xtr, ytr), batch_size=batch_size,
        shuffle=True, generator=torch.Generator().manual_seed(seed),
    )

    start = time.perf_counter()
    for epoch in range(1, epochs + 1):
        model.train()
        for xb, yb in loader:
            optimizer.zero_grad()
            loss = loss_fn(model(xb), yb)
            loss.backward()
            optimizer.step()
        if epoch in (1, 5, 10, 20, 30):
            model.eval()
            with torch.no_grad():
                acc = (model(Xte).argmax(1) == yte).float().mean().item()
            print(f"epoch {epoch:>2} batch_loss {loss.item():.4f} test_acc {acc:.4f}")
    seconds = time.perf_counter() - start

    model.eval()
    with torch.no_grad():
        preds = model(Xte).argmax(1)
        accuracy = float((preds == yte).float().mean())

    baseline = LogisticRegression(max_iter=1000).fit(scaler.transform(X_train), y_train)
    baseline_acc = float(baseline.score(scaler.transform(X_test), y_test))

    OUT.mkdir(exist_ok=True)
    torch.save(model.state_dict(), OUT / "digits_mlp.pt")
    joblib.dump(scaler, OUT / "digits_scaler.joblib")      # travels with the weights

    report = {
        "seed": seed,
        "epochs": epochs,
        "batch_size": batch_size,
        "lr": lr,
        "params": sum(p.numel() for p in model.parameters()),
        "n_train": int(len(X_train)),
        "n_test": int(len(X_test)),
        "accuracy": round(accuracy, 4),
        "errors": int((preds != yte).sum()),
        "baseline_logistic": round(baseline_acc, 4),
        "per_class_recall": {
            int(c): round(float((preds[yte == c] == c).float().mean()), 3) for c in range(10)
        },
        "train_seconds": round(seconds, 2),
        "artifacts": ["models/digits_mlp.pt", "models/digits_scaler.joblib"],
        "torch_version": torch.__version__,
    }
    (OUT / "report.json").write_text(json.dumps(report, indent=2), encoding="utf-8")
    print(json.dumps(report, indent=2))
    return report


if __name__ == "__main__":
    main()
