"""Pure note logic. No files, no terminals, no surprises."""


def make_note(text, created):
    """Validate and build a note dictionary."""
    if not isinstance(text, str) or not text.strip():
        raise ValueError("note text must be a non-empty string")
    return {"text": text.strip(), "created": created}


def search(notes, term):
    """Case-insensitive substring search."""
    needle = term.lower().strip()
    if not needle:
        raise ValueError("search term must not be empty")
    return [n for n in notes if needle in n["text"].lower()]
