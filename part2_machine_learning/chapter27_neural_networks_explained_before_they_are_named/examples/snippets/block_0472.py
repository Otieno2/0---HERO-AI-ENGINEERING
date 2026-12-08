def xor_net(x1, x2):
    h1 = step(x1 + x2 - 1.5)          # "both present"   → AND
    h2 = step(x1 + x2 - 0.5)          # "either present" → OR
    out = step(1.0 * h2 - 1.0 * h1 - 0.5)   # "either but not both"
    return out, h1, h2
