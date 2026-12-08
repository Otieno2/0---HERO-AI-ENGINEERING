"""Pure de-duplication helpers."""


def unique_lines(lines):
    """Return unique non-blank lines, preserving first-seen order."""
    seen = set()
    out = []
    for line in lines:
        clean = line.strip()
        if not clean or clean in seen:
            continue
        seen.add(clean)
        out.append(clean)
    return out
