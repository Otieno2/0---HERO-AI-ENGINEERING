numbers = [4, 8, 15, 16, 23, 42]

# 1. SUM
total = 0
for n in numbers:
    total = total + n
print(total)                     # 108

# 2. COUNT with a condition
big = 0
for n in numbers:
    if n > 15:
        big = big + 1
print(big)                       # 3

# 3. FIND THE MAXIMUM
largest = numbers[0]
for n in numbers:
    if n > largest:
        largest = n
print(largest)                   # 42

# 4. BUILD A NEW LIST
evens = []
for n in numbers:
    if n % 2 == 0:
        evens.append(n)
print(evens)                     # [4, 8, 16, 42]

# 5. TRANSFORM INTO A DIFFERENT SHAPE
index = {}
for n in numbers:
    index[n] = n * n
print(index[15])                 # 225
