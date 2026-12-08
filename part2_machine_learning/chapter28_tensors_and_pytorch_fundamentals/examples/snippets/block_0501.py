import torch.nn as nn
layer = nn.Linear(2, 3)
print(layer.weight.shape, layer.bias.shape)
print(sum(p.numel() for p in layer.parameters()))
