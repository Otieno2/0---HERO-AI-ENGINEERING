from __future__ import annotations

import json
import re
from pathlib import Path

EMAIL = re.compile(r"\b[\w.+-]+@[\w.-]+\.[A-Za-z]{2,}\b")
URL = re.compile(r"\b(?:https?://|www\.)\S+", re.IGNORECASE)
PHONE = re.compile(r"(?<!\w)(?:\+?\d[\d ()-]{7,}\d)(?!\w)")
SENSITIVE_LINE = re.compile(
    r"^\s*(?:date of birth|dob|age|gender|sex|race|ethnicity|religion|"
    r"disability|marital status|nationality|sexual orientation|photo)\s*:", re.IGNORECASE
)


def redact_personal_data(text: str) -> tuple[str, list[str]]:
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


def load_criteria(path: Path) -> list[dict]:
    payload = json.loads(path.read_text(encoding="utf-8"))
    criteria = payload.get("criteria")
    if not isinstance(criteria, list) or not criteria:
        raise ValueError("Criteria file must contain a non-empty 'criteria' array")
    ids = [x.get("id") for x in criteria]
    if any(not isinstance(value, str) or not value.strip() for value in ids) or len(ids) != len(set(ids)):
        raise ValueError("Each criterion needs a unique non-empty string id")
    return criteria


def validate_analysis(data: dict, resume_text: str, criteria: list[dict]) -> tuple[dict, list[str]]:
    required = {"evidence_summary", "criteria", "questions_for_human", "limitations"}
    missing = required - data.keys()
    if missing:
        raise ValueError(f"Analysis is missing fields: {', '.join(sorted(missing))}")
    allowed_ids = {item["id"] for item in criteria}
    returned_ids = set()
    warnings = []
    source = " ".join(resume_text.casefold().split())
    for item in data["criteria"]:
        criterion_id = item.get("criterion_id")
        if criterion_id not in allowed_ids:
            warnings.append(f"Unknown criterion id: {criterion_id}")
            continue
        returned_ids.add(criterion_id)
        for quote in item.get("evidence_quotes", []):
            normalised_quote = " ".join(str(quote).casefold().split())
            if not normalised_quote or normalised_quote not in source:
                warnings.append(f"Quote for {criterion_id} was not found verbatim in the resume")
    for missing_id in sorted(allowed_ids - returned_ids):
        warnings.append(f"No result returned for criterion: {missing_id}")
    return data, warnings


def analyse_resume(resume_text: str, criteria: list[dict]) -> tuple[dict, list[str]]:
    safe_text, redacted = redact_personal_data(resume_text)
    source = " ".join(safe_text.casefold().split())
    results = []
    for criterion in criteria:
        description = criterion.get("description", "").strip()
        label = criterion.get("label", criterion["id"])
        tokens = [t for t in re.findall(r"[a-zA-Z0-9+#.]+", description.casefold()) if len(t) > 2]
        evidence = []
        for sentence in re.split(r"(?<=[.!?])\s+|\n+", safe_text):
            sentence = sentence.strip()
            if sentence and tokens and any(token in sentence.casefold() for token in tokens):
                if " ".join(sentence.casefold().split()) in source:
                    evidence.append(sentence)
        results.append({"criterion_id": criterion["id"], "label": label, "evidence_quotes": evidence[:5],
                        "status": "evidence_found" if evidence else "not_found_in_text"})
    result = {
        "evidence_summary": "Evidence organiser only. Absence of a quote does not prove absence of a skill.",
        "criteria": results,
        "questions_for_human": ["Ask the applicant to describe a specific example for any criterion requiring clarification."],
        "limitations": ["No candidate score or ranking is produced.", "Human review is required.", "Text extraction may omit information from complex layouts."],
        "redacted_fields": redacted,
    }
    return result, []


def extract_pdf_text(path: Path) -> str:
    try:
        from pypdf import PdfReader
    except ImportError as exc:
        raise RuntimeError("Install pypdf from requirements-pdf.txt to read PDFs") from exc
    reader = PdfReader(str(path))
    return "\n".join(page.extract_text() or "" for page in reader.pages)


def render_markdown(result: dict, warnings: list[str]) -> str:
    lines = ["# Resume evidence review", "", "> This report is not a hiring recommendation, score or ranking.", "", result["evidence_summary"], ""]
    for item in result["criteria"]:
        lines += [f"## {item['label']}", "", f"Status: `{item['status']}`", ""]
        lines += [f"- Evidence: “{quote}”" for quote in item["evidence_quotes"]] or ["- No matching text found in the extracted document."]
        lines.append("")
    lines += ["## Questions for human review", ""] + [f"- {x}" for x in result["questions_for_human"]]
    lines += ["", "## Limitations", ""] + [f"- {x}" for x in result["limitations"]]
    if result.get("redacted_fields"):
        lines += ["", "Redacted labels: " + ", ".join(result["redacted_fields"])]
    if warnings:
        lines += ["", "## Validation warnings", ""] + [f"- {x}" for x in warnings]
    return "\n".join(lines) + "\n"
