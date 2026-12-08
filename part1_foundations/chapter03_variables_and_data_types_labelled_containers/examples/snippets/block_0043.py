# Way 1: with a temporary variable
a, b = 5, 3
temp = a
a = b
b = temp
print("way 1:", a, b)

# Way 2: Python's tuple swap (this is the idiomatic form)
a, b = 5, 3
a, b = b, a
print("way 2:", a, b)

# Way 3: the wrong way — no temporary
a, b = 5, 3
a = b
b = a
print("way 3:", a, b)
