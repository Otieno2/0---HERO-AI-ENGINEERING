merged, i = [], 0
while i < len(symbols):
    if i < len(symbols) - 1 and symbols[i] == a and symbols[i + 1] == b:
        merged.append(a + b)
        i += 2                    # consume BOTH symbols
    else:
        merged.append(symbols[i])
        i += 1                    # consume one
