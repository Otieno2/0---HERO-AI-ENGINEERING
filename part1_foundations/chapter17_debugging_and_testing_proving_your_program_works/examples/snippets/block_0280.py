def chunk(items, size):
    chunks = []
    for i in range(0, len(items), size + 1):
        chunks.append(items[i:i + size])
    return chunks
