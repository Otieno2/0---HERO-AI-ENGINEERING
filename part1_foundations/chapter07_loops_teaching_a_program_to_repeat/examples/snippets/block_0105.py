data = [12, 7, 19, 4, 15, 8]

total = 0
count = 0
largest = data[0]
smallest = data[0]

for value in data:
    total = total + value
    count = count + 1
    if value > largest:
        largest = value
    if value < smallest:
        smallest = value

mean = total / count
print("count :", count)
print("sum   :", total)
print("mean  :", round(mean, 2))
print("max   :", largest)
print("min   :", smallest)
print("range :", largest - smallest)
