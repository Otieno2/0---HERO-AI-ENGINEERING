"""moons.py — the first complete training run."""
import torch
import torch.nn as nn
from sklearn.datasets import make_moons
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler

# ---- data -----------------------------------------------------------------
X, y = make_moons(n_samples=400, noise=0.20, random_state=0)
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.25, random_state=0, stratify=y
)
scaler = StandardScaler().fit(X_train)
X_train_t = torch.tensor(scaler.transform(X_train), dtype=torch.float32)
X_test_t = torch.tensor(scaler.transform(X_test), dtype=torch.float32)
y_train_t = torch.tensor(y_train, dtype=torch.float32).unsqueeze(1)
y_test_t = torch.tensor(y_test, dtype=torch.float32).unsqueeze(1)

# ---- model ----------------------------------------------------------------
torch.manual_seed(0)
model = nn.Sequential(
    nn.Linear(2, 16), nn.Tanh(),
    nn.Linear(16, 16), nn.Tanh(),
    nn.Linear(16, 1),
)
optimizer = torch.optim.Adam(model.parameters(), lr=0.03)
loss_fn = nn.BCEWithLogitsLoss()
print("parameters:", sum(p.numel() for p in model.parameters()))

# ---- training loop --------------------------------------------------------
for epoch in range(1, 301):
    model.train()
    optimizer.zero_grad()
    loss = loss_fn(model(X_train_t), y_train_t)
    loss.backward()
    optimizer.step()

    if epoch % 50 == 0:
        model.eval()
        with torch.no_grad():
            train_acc = ((torch.sigmoid(model(X_train_t)) > 0.5).float() == y_train_t).float().mean().item()
            test_acc = ((torch.sigmoid(model(X_test_t)) > 0.5).float() == y_test_t).float().mean().item()
        print(f"epoch {epoch:>3} loss {loss.item():.4f} "
              f"train_acc {train_acc:.3f} test_acc {test_acc:.3f}")

# ---- baseline -------------------------------------------------------------
baseline = LogisticRegression().fit(scaler.transform(X_train), y_train)
print("logistic regression test acc:", round(baseline.score(scaler.transform(X_test), y_test), 3))
