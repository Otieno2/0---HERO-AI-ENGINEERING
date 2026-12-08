"""Split sequences into chunks. This version has a bug."""


def chunk(items, size):
    """Split items into consecutive chunks of `size`; last may be shorter."""
    chunks = []
    for i in range(0, len(items), size + 1):
        chunks.append(items[i:i + size])
    return chunks
