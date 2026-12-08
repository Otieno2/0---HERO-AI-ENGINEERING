def chunk(items, size):
    if not isinstance(size, int) or size <= 0:
        raise ValueError(f"size must be a positive int, got {size!r}")
    return [items[i:i + size] for i in range(0, len(items), size)]
