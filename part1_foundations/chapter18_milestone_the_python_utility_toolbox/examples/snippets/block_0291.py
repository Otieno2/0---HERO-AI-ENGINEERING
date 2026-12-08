"""Pure text statistics. No file access, no printing."""

import re

_WORD = re.compile(r"[a-z0-9']+")


def words(text: str):
    """Return lowercase words with punctuation stripped."""
    return _WORD.findall(text.lower())


def line_count(text: str) -> int:
    return len(text.splitlines())


def char_count(text: str) -> int:
    return len(text)


def word_count(text: str) -> int:
    return len(words(text))


def top_words(text: str, n: int = 3):
    """Return the n most common words as (word, count), ties broken alphabetically."""
    counts = {}
    for w in words(text):
        counts[w] = counts.get(w, 0) + 1
    ranked = sorted(counts.items(), key=lambda kv: (-kv[1], kv[0]))
    return ranked[:n]
