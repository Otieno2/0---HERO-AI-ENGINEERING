def gradcheck(dtype, eps):
    torch.manual_seed(0)
    net = nn.Sequential(nn.Linear(2, 3), nn.Tanh(), nn.Linear(3, 1)).to(dtype)
    Xg = torch.tensor([[0.5, -1.2], [1.0, 0.3], [-0.4, 0.8], [1.5, -0.7]], dtype=dtype)
    yg = torch.tensor([[1.0], [0.0], [1.0], [0.0]], dtype=dtype)

    def loss_now():
        return ((net(Xg) - yg) ** 2).mean()

    loss_now().backward()
    saved = [p.grad.detach().clone().view(-1) for p in net.parameters()]

    worst = 0.0
    for index, p in enumerate(net.parameters()):
        flat = p.detach().view(-1)
        for i in range(flat.numel()):
            original = flat[i].item()
            with torch.no_grad():
                flat[i] = original + eps
            plus = loss_now().item()
            with torch.no_grad():
                flat[i] = original - eps
            minus = loss_now().item()
            with torch.no_grad():
                flat[i] = original
            worst = max(worst, abs((plus - minus) / (2 * eps) - saved[index][i].item()))
    return worst
