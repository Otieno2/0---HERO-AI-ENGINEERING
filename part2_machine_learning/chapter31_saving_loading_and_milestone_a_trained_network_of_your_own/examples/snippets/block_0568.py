ytr = torch.tensor(y_train)
yte = torch.tensor(y_test)
model = nn.Sequential(nn.Linear(64, 64), nn.ReLU(), nn.Linear(64, 10))
loss_fn = nn.CrossEntropyLoss()
