numbers = [1, 2, 3, 4, 5, 6]

for n in numbers:
    if n % 2 == 0:
        numbers.remove(n)      # WRONG
print(numbers)                 # [1, 3, 5]  ← looks right here, but...
