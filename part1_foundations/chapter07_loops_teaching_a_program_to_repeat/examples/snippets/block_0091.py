temperatures = [-5, -12, -3]
largest = 0                 # BUG: 0 is warmer than every real value
for t in temperatures:
    if t > largest:
        largest = t
print(largest)              # 0  ← not in the data
