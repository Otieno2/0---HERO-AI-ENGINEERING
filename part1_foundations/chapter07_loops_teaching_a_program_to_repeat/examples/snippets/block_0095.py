for n in range(1, 10):
    if n == 4:
        break          # leave the loop entirely
    print(n)           # 1 2 3

for n in range(1, 10):
    if n % 2 == 0:
        continue       # skip the rest of THIS iteration
    print(n)           # 1 3 5 7 9
