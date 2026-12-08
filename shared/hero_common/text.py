from __future__ import annotations

import re
from collections import Counter

_WORD = re.compile(r"[a-zA-Z0-9][a-zA-Z0-9_'-]*")


def words(text: str) -> list[str]:
    """Return case-folded word tokens."""
    return [match.group(0).casefold() for match in _WORD.finditer(text)]


def normalise(text: str) -> str:
    """Normalise whitespace and case for exact-quote comparisons."""
    return " ".join(text.casefold().split())


def lexical_score(query: str, text: str) -> float:
    """A transparent baseline score: fraction of unique query tokens present."""
    stop_words = {"a", "an", "and", "are", "as", "at", "be", "by", "for", "from", "how", "i", "in", "is", "it", "of", "on", "or", "the", "to", "was", "what", "when", "where", "which", "who", "why", "with"}
    terms = set(words(query)) - stop_words
    if not terms:
        return 0.0
    present = set(words(text))
    return len(terms & present) / len(terms)


def chunk_words(text: str, max_words: int = 180, overlap_words: int = 30) -> list[str]:
    if max_words < 1 or overlap_words < 0 or overlap_words >= max_words:
        raise ValueError("Require max_words > overlap_words >= 0")
    tokens = text.split()
    if not tokens:
        return []
    step = max_words - overlap_words
    return [" ".join(tokens[i:i + max_words]) for i in range(0, len(tokens), step)]


def safe_excerpt(text: str, limit: int = 420) -> str:
    compact = " ".join(text.split())
    if len(compact) <= limit:
        return compact
    return compact[: limit - 1].rstrip() + "…"
