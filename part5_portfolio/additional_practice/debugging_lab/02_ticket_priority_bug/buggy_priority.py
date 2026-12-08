def most_urgent_priority(matches: list[str]) -> str:
    """Return the most urgent label from a non-empty list."""
    if not matches:
        return "low"
    return max(matches)  # Deliberate bug: lexical order is not severity order.
