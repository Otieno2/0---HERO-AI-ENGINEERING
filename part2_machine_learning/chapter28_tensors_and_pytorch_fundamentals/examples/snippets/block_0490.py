c = torch.tensor([1., 2., 3.])        # shape (3,)
d = torch.tensor([[1.], [2.], [3.]])  # shape (3, 1)

print((c + d).shape)                  # torch.Size([3, 3])
print(c + d)
