model.eval()
with torch.no_grad():
    preds = model(X_test_t).argmax(1)
for c in range(10):
    mask = y_test_t == c
    print(c, round(float((preds[mask] == c).float().mean()), 3))
