"""A tiny persistent notes store backed by JSON."""

import json
from datetime import datetime, timezone
from typing import Optional
from pathlib import Path

STORE = Path("notes.json")


def load_notes(path: Path = STORE):
    """Return the list of notes, or an empty list if the file is absent."""
    if not path.exists():
        return []
    with open(path, encoding="utf-8") as f:
        try:
            data = json.load(f)
        except json.JSONDecodeError as err:
            raise ValueError(f"{path} is not valid JSON: {err}") from err
    if not isinstance(data, list):
        raise ValueError("notes file must contain a JSON array")
    return data


def save_notes(notes, path: Path = STORE):
    """Write the notes atomically-ish, with a trailing newline."""
    with open(path, "w", encoding="utf-8") as f:
        json.dump(notes, f, indent=2, ensure_ascii=False)
        f.write("\n")


def add_note(text, path: Path = STORE):
    """Append a note with an ISO-8601 UTC timestamp."""
    if not text.strip():
        raise ValueError("note text must not be empty")
    notes = load_notes(path)
    notes.append({
        "text": text.strip(),
        "created": datetime.now(timezone.utc).isoformat(timespec="seconds"),
    })
    save_notes(notes, path)
    return notes


def search(term, path: Path = STORE):
    """Case-insensitive substring search over note text."""
    needle = term.lower()
    return [n for n in load_notes(path) if needle in n["text"].lower()]


def main():
    path = Path("notes_demo.json")
    if path.exists():
        path.unlink()

    add_note("json is text, not an object", path)
    add_note("always pass allow_nan=False", path)
    add_note("validate at the boundary", path)

    notes = load_notes(path)
    print(f"total notes: {len(notes)}")

    hits = search("json", path)
    print(f"search 'json': {len(hits)} match")
    for n in hits:
        print("  -", n["text"])

    print("keys:", sorted(notes[0].keys()))
    print("first 3 chars of created:", notes[0]["created"][:3])


if __name__ == "__main__":
    main()
