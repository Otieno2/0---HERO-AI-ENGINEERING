"""Small statistics helpers used by the book's examples."""


def mean(values):
    """Return the arithmetic mean, or None for an empty sequence."""
    if not values:
        return None
    total = 0
    for v in values:
        total = total + v
    return total / len(values)


def median(values):
    """Return the median, or None for an empty sequence."""
    if not values:
        return None
    ordered = sorted(values)
    n = len(ordered)
    middle = n // 2
    if n % 2 == 1:
        return ordered[middle]
    return (ordered[middle - 1] + ordered[middle]) / 2


if __name__ == "__main__":
    print("self-test:", mean([1, 2, 3]), median([1, 2, 3, 4]))
