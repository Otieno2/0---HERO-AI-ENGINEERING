x = torch.tensor([1.0, 2.0, 3.0])
w = torch.tensor(2.0, requires_grad=True)
b = torch.tensor(1.0, requires_grad=True)
y = torch.tensor([3.0, 5.0, 6.5])

pred = w * x + b
loss = ((pred - y) ** 2).mean()

print(pred.tolist())          # [3.0, 5.0, 7.0]
print((pred - y).tolist())    # [0.0, 0.0, 0.5]
print(loss.item())            # 0.083333...
loss.backward()
print(w.grad, b.grad)         # tensor(1.0) tensor(0.3333)
