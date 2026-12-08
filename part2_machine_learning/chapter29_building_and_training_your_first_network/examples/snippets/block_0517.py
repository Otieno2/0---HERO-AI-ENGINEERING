def accuracy(model, X, y) -> float:
    model.eval()
    with torch.no_grad():
        preds = (torch.sigmoid(model(X)) > 0.5).float()
    return float((preds == y).float().mean())
