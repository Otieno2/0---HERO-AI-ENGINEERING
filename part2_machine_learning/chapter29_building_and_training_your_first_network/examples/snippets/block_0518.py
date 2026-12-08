loader = torch.utils.data.DataLoader(
    torch.utils.data.TensorDataset(X_train_t, y_train_t),
    batch_size=64, shuffle=True,
    generator=torch.Generator().manual_seed(0),
)
