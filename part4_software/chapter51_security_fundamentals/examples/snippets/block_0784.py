import secrets


def token_is_valid(supplied: str, expected: str | None) -> bool:
    if expected is None:
        return False

    return secrets.compare_digest(supplied, expected)
