"""torch_basics.py — one problem, solved by three routes."""
import torch

torch.manual_seed(0)

# data: y = 3x - 2, with a little noise
x = torch.linspace(-1, 1, 20).unsqueeze(1)          # (20, 1)
true_w, true_b = 3.0, -2.0
y = true_w * x + true_b + 0.1 * torch.randn(20, 1)

# route 1: least squares, closed form
A = torch.cat([x, torch.ones_like(x)], dim=1)       # (20, 2)
solution = torch.linalg.lstsq(A, y).solution
print("closed form:", solution.flatten().tolist())

# route 2: gradient descent by hand, using autograd
w = torch.zeros(1, 1, requires_grad=True)
b = torch.zeros(1, 1, requires_grad=True)
lr = 0.1
for step in range(200):
    pred = x @ w + b
    loss = ((pred - y) ** 2).mean()
    loss.backward()
    with torch.no_grad():
        w -= lr * w.grad
        b -= lr * b.grad
    w.grad.zero_()
    b.grad.zero_()
print("hand descent:", [round(w.item(), 4), round(b.item(), 4)], "loss", round(loss.item(), 5))

# route 3: the idiomatic version with an optimiser
model = torch.nn.Linear(1, 1)
opt = torch.optim.SGD(model.parameters(), lr=0.1)
loss_fn = torch.nn.MSELoss()
for step in range(200):
    opt.zero_grad()
    loss = loss_fn(model(x), y)
    loss.backward()
    opt.step()
print("optimiser:", [round(p.item(), 4) for p in model.parameters()], "loss", round(loss.item(), 5))
