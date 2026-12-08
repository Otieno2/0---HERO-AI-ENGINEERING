"""Pure note logic: validation, creation, search."""

from datetime import datetime, timezone


def now_iso() -> str:
    return datetime.now(timezone.utc).isoformat(timespec="seconds")


def make_note(text: str, created: Optional[str] = None) -> dict:
    if not isinstance(text, str) or not text.strip():
        raise ValueError("note text must be a non-empty string")
    return {"text": text.strip(), "created": created or now_iso()}


def search(notes, term: str):
    needle = term.lower().strip()
    if not needle:
        raise ValueError("search term must not be empty")
    return [n for n in notes if needle in n["text"].lower()]


def summarise(notes):
    return {"count": len(notes), "chars": sum(len(n["text"]) for n in notes)}
