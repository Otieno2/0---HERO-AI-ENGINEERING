loader = torch.utils.data.DataLoader(
    torch.utils.data.TensorDataset(Xtr, ytr), batch_size=batch_size,
    shuffle=True, generator=torch.Generator().manual_seed(seed),
)
