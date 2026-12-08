from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path

from hero_common.text import lexical_score, safe_excerpt


@dataclass(frozen=True)
class Evidence:
    text: str
    source: str
    score: float


def load_text_files(folder: Path) -> list[tuple[str, str]]:
    records = []
    for path in sorted(Path(folder).glob("*.txt")):
        text = path.read_text(encoding="utf-8")
        if text.strip(): records.append((path.name, text))
    return records


def select_evidence(question: str, records: list[tuple[str, str]], minimum_score: float = 0.2) -> list[Evidence]:
    if not question.strip(): raise ValueError("Question must not be empty")
    candidates = [Evidence(safe_excerpt(text), name, lexical_score(question, text)) for name, text in records]
    return sorted((x for x in candidates if x.score >= minimum_score), key=lambda item: item.score, reverse=True)
