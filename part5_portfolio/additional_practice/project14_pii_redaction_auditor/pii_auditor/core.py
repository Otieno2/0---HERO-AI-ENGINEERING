from __future__ import annotations

import re
from dataclasses import dataclass
from typing import Pattern


PATTERNS: dict[str, Pattern[str]] = {
    "email": re.compile(r"(?<![\w.+-])[A-Z0-9._%+-]+@[A-Z0-9.-]+\.[A-Z]{2,}(?![\w.-])", re.IGNORECASE),
    "phone": re.compile(r"(?<!\w)(?:\+?\d[\d .()\-]{5,}\d)(?!\w)"),
    "api_token": re.compile(r"\bsk-[A-Za-z0-9_-]{12,}\b"),
}


@dataclass(frozen=True)
class Finding:
    kind: str
    start: int
    end: int


def scan_text(text: str) -> list[Finding]:
    findings = []
    for kind, pattern in PATTERNS.items():
        findings.extend(Finding(kind, match.start(), match.end()) for match in pattern.finditer(text))
    findings.sort(key=lambda item: (item.start, item.end))
    # Resolve overlaps deterministically by keeping the first, earliest-starting match.
    non_overlapping: list[Finding] = []
    for finding in findings:
        if non_overlapping and finding.start < non_overlapping[-1].end:
            continue
        non_overlapping.append(finding)
    return non_overlapping


def redact_text(text: str, replacement: str = "[REDACTED]") -> tuple[str, list[Finding]]:
    findings = scan_text(text)
    redacted = text
    for finding in reversed(findings):
        redacted = redacted[:finding.start] + replacement + redacted[finding.end:]
    return redacted, findings
