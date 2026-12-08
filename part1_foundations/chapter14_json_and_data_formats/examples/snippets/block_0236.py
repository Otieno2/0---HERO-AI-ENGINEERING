def parse_student(payload):
    """Validate one decoded JSON object and return a clean record."""
    if not isinstance(payload, dict):
        raise ValueError("expected a JSON object")
    name = payload.get("name")
    if not isinstance(name, str) or not name.strip():
        raise ValueError("name must be a non-empty string")
    marks = payload.get("marks", [])
    if not isinstance(marks, list):
        raise ValueError("marks must be a list")
    clean_marks = []
    for m in marks:
        if isinstance(m, bool) or not isinstance(m, (int, float)):
            raise ValueError(f"mark is not a number: {m!r}")
        if not (0 <= m <= 100):
            raise ValueError(f"mark out of range: {m}")
        clean_marks.append(float(m))
    return {"name": name.strip(), "marks": clean_marks}
