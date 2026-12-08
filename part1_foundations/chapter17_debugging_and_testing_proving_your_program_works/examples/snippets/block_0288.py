import random
random.seed(0)
for _ in range(200):
    n = random.randint(0, 40)
    size = random.randint(1, 7)
    items = list(range(n))
    flattened = [x for c in chunk(items, size) for x in c]
    assert flattened == items, (n, size)
print("randomised invariant holds for 200 cases")
