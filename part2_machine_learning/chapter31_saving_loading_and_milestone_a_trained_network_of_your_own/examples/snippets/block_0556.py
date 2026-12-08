torch.save(model.state_dict(), "models/digits_mlp.pt")

fresh = nn.Sequential(nn.Linear(64, 64), nn.ReLU(), nn.Linear(64, 10))
fresh.load_state_dict(torch.load("models/digits_mlp.pt", weights_only=True))
fresh.eval()

with torch.no_grad():
    same = torch.equal(model(X_test_t).argmax(1), fresh(X_test_t).argmax(1))
    delta = (model(X_test_t) - fresh(X_test_t)).abs().max().item()
print(same, delta, os.path.getsize("models/digits_mlp.pt"))
