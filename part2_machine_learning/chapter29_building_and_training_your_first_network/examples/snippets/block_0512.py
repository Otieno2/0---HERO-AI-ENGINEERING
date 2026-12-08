import torch.nn as nn

model = nn.Sequential(
    nn.Linear(2, 16), nn.Tanh(),
    nn.Linear(16, 16), nn.Tanh(),
    nn.Linear(16, 1),
)
print(sum(p.numel() for p in model.parameters()))     # 337
