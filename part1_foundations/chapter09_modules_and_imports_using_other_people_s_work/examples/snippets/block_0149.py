"""Text helpers."""


def slugify(title: str) -> str:
    """Turn a title into a URL-friendly slug."""
    return "-".join(title.lower().split())


def word_count(text: str) -> int:
    """Count whitespace-separated words."""
    return len(text.split())
