loss2 = ((w * x + b - y) ** 2).mean()
loss2.backward(retain_graph=True)
print(w.grad)            # tensor(2.0)  ← 1.0 + 1.0
