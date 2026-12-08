import torch.nn as nn

model = nn.Sequential(
    nn.Linear(64, 64), nn.ReLU(),
    nn.Linear(64, 10),
)
print(sum(p.numel() for p in model.parameters()))     # 4810
