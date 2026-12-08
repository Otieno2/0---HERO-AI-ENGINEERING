def depth_grads(act, depth=8, width=16, seed=0):
    torch.manual_seed(seed)
    layers, d = [], 2
    for _ in range(depth):
        layers += [nn.Linear(d, width), act()]
        d = width
    layers.append(nn.Linear(d, 1))
    net = nn.Sequential(*layers)
    ((net(torch.randn(64, 2)) - torch.randn(64, 1)) ** 2).mean().backward()
    return [float(f"{p.grad.norm():.2e}") for n, p in net.named_parameters()
            if n.endswith("weight")]
