import collections


def build(lines: list[str], order: int) -> dict:
    """order=1 is unigram (no context), order=2 bigram (1 char of context), etc."""
    counts: dict[str, collections.Counter] = collections.defaultdict(collections.Counter)
    for line in lines:
        padded = "^" * (order - 1) + line + "$" * (order - 1)   # markers both ends
        for i in range(len(padded) - order):
            counts[padded[i:i + order]][padded[i + order]] += 1
    return counts
