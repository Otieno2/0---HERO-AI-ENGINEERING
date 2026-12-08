names = ["Amina", "John", "Fatima"]

for i, name in enumerate(names):
    print(i, name)          # 0 Amina / 1 John / 2 Fatima

for i, name in enumerate(names, start=1):
    print(f"{i}. {name}")   # 1. Amina / 2. John / 3. Fatima

for a, b in zip([1, 2, 3], ["x", "y", "z"]):
    print(a, b)             # 1 x / 2 y / 3 z
