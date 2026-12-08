if epoch in (1, 5, 10, 20, 30):
    model.eval()
    with torch.no_grad():
        acc = (model(X_test_t).argmax(1) == y_test_t).float().mean().item()
    print(f"epoch {epoch:>2} batch_loss {loss.item():.4f} test_acc {acc:.4f}")
