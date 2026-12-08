def to_binary(n: int) -> str:
    """Return the binary representation of a non-negative integer."""
    if n == 0:
        return "0"
    if n < 0:
        raise ValueError("to_binary expects a non-negative integer")
    bits = []
    while n > 0:
        bits.append(str(n % 2))
        n = n // 2
    bits.reverse()
    return "".join(bits)


def to_decimal(bits: str) -> int:
    """Return the integer value of a binary string such as '1101'."""
    if not bits or any(ch not in "01" for ch in bits):
        raise ValueError("to_decimal expects a non-empty string of 0s and 1s")
    value = 0
    for ch in bits:
        value = value * 2 + int(ch)
    return value


if __name__ == "__main__":
    for n in [0, 1, 2, 5, 13, 200, 255]:
        b = to_binary(n)
        back = to_decimal(b)
        status = "ok" if back == n else "MISMATCH"
        print(f"{n:>4} -> {b:>8} -> {back:>4}  {status}")
