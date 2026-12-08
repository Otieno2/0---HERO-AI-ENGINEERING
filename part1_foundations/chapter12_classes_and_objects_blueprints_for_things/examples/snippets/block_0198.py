class Student:
    def __init__(self, name, marks):
        if not isinstance(name, str) or not name.strip():
            raise ValueError("name must be a non-empty string")
        if not marks:
            raise ValueError("marks must not be empty")
        for m in marks:
            if not isinstance(m, (int, float)) or not (0 <= m <= 100):
                raise ValueError(f"invalid mark: {m!r}")

        self.name = name.strip()
        self.marks = list(marks)      # copy: the caller keeps their list
