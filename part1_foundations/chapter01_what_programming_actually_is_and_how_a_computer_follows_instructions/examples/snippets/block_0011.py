number = 13
bits = []

while number > 0:
    remainder = number % 2
    bits.append(str(remainder))
    number = number // 2

bits.reverse()
print("".join(bits))
