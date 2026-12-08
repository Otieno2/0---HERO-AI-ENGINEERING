import re


EMAIL = re.compile(r"\b[\w.+-]+@[\w.-]+\.[A-Za-z]{2,}\b")
URL = re.compile(r"\b(?:https?://|www\.)\S+", re.IGNORECASE)
PHONE = re.compile(r"(?<!\w)(?:\+?\d[\d ()-]{7,}\d)(?!\w)")
SENSITIVE_LINE = re.compile(
    r"^\s*(?:date of birth|dob|age|gender|sex|race|ethnicity|religion|"
    r"disability|marital status|nationality|sexual orientation|photo)\s*:",
    re.IGNORECASE,
)


def redact_personal_data(text: str):
    cleaned_lines = []
    removed_labels = []

    for line in text.splitlines():
        if SENSITIVE_LINE.match(line):
            label = line.split(":", 1)[0].strip()
            removed_labels.append(label)
            cleaned_lines.append(f"[REDACTED {label.upper()}]")
            continue

        line = EMAIL.sub("[REDACTED EMAIL]", line)
        line = URL.sub("[REDACTED URL]", line)
        line = PHONE.sub("[REDACTED PHONE]", line)
        cleaned_lines.append(line)

    return "\n".join(cleaned_lines).strip(), removed_labels
