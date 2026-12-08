def duplicate_email_rows(emails: list[str]) -> list[tuple[int, int]]:
    """Return (first_row, duplicate_row) pairs; row numbers start at 1."""
    seen: dict[str, int] = {}
    duplicates = []
    for row_number, email in enumerate(emails, start=1):
        key = email.strip()  # Deliberate bug: comparison policy is incomplete.
        if key in seen:
            duplicates.append((seen[key], row_number))
        else:
            seen[key] = row_number
    return duplicates
