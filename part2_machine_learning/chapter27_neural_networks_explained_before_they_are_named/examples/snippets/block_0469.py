points = [(1.2, 0.1), (0.6, 0.5), (0.2, 0.9), (0.9, 0.2)]

# policy A: the first signal matters half as much as the second
[step(0.5*a + 1*b - 1) for a, b in points]   # → [0, 0, 1, 0]

# policy B: the first signal matters twice as much
[step(2*a + 1*b - 1) for a, b in points]     # → [1, 1, 1, 1]
