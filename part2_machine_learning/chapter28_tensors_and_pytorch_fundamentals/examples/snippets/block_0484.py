import torch

a = torch.tensor([[1., 2.], [3., 4.]])
b = torch.tensor([[1.], [1.]])
i = torch.tensor([1, 2])

print(a.shape, b.shape, a.dtype)        # torch.Size([2, 2]) torch.Size([2, 1]) torch.float32
print(i.dtype)                          # torch.int64
print((a @ b).tolist())                 # [[3.0], [7.0]]
