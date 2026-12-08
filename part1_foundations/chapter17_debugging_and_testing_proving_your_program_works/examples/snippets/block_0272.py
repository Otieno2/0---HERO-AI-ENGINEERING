# bug.py
def chunk(items, size):
    """Split items into consecutive chunks of `size` (last may be shorter)."""
    chunks = []
    for i in range(0, len(items), size + 1):     # <-- suspect line
        chunks.append(items[i:i + size])
    return chunks


print(chunk([1, 2, 3, 4, 5, 6, 7], 3))
