"""Exercise 4 · Chunks"""


def chunk(items, size):
    chunks = []
    for start in range(0, len(items), size):
        chunks.append(items[start : start + size])
    return chunks
