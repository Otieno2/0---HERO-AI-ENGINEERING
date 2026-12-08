from __future__ import annotations

import json
from dataclasses import asdict, dataclass
from datetime import date
from pathlib import Path

from hero_common.jsonio import write_json_atomic
from hero_common.text import chunk_words, lexical_score, safe_excerpt

TRUST_TIERS = {"primary", "secondary", "archive"}


@dataclass(frozen=True)
class Passage:
    chunk_id: str
    source_id: str
    title: str
    domain: str
    trust_tier: str
    effective_date: str | None
    text: str


def load_metadata(path: Path) -> list[dict]:
    payload = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(payload, list):
        raise ValueError("Metadata JSON must be an array")
    ids = set()
    for item in payload:
        for field in ("file", "source_id", "title", "domain", "trust_tier"):
            if not item.get(field):
                raise ValueError(f"Metadata entry is missing {field}")
        if item["trust_tier"] not in TRUST_TIERS:
            raise ValueError(f"Unsupported trust tier: {item['trust_tier']}")
        if item["source_id"] in ids:
            raise ValueError(f"Duplicate source_id: {item['source_id']}")
        ids.add(item["source_id"])
        if item.get("effective_date"):
            date.fromisoformat(item["effective_date"])
    return payload


def make_passages(source: dict, text: str, max_words: int = 180, overlap_words: int = 30) -> list[Passage]:
    chunks = chunk_words(text, max_words=max_words, overlap_words=overlap_words)
    return [Passage(f"{source['source_id']}:chunk-{i+1:04d}", source["source_id"], source["title"],
                    source["domain"], source["trust_tier"], source.get("effective_date"), chunk)
            for i, chunk in enumerate(chunks)]


class DomainIndex:
    def __init__(self, path: Path):
        self.path = Path(path)
        self.passages: list[Passage] = []
        if self.path.exists():
            raw = json.loads(self.path.read_text(encoding="utf-8"))
            self.passages = [Passage(**x) for x in raw]

    def save(self):
        write_json_atomic(self.path, [asdict(x) for x in self.passages])

    def ingest(self, corpus: Path, metadata_path: Path) -> int:
        metadata = load_metadata(metadata_path)
        all_passages = []
        for source in metadata:
            file_path = corpus / source["file"]
            if not file_path.is_file():
                raise FileNotFoundError(f"Corpus file not found: {file_path}")
            text = file_path.read_text(encoding="utf-8")
            all_passages.extend(make_passages(source, text))
        self.passages = all_passages
        self.save()
        return len(all_passages)

    def retrieve(self, question: str, *, domain: str | None = None, limit: int = 6,
                 as_of: str | None = None, include_archive: bool = False) -> list[dict]:
        if not question.strip():
            raise ValueError("Question cannot be empty")
        cutoff = date.fromisoformat(as_of) if as_of else None
        ranked = []
        for passage in self.passages:
            if domain and passage.domain != domain:
                continue
            if passage.trust_tier == "archive" and not include_archive:
                continue
            if cutoff and passage.effective_date and date.fromisoformat(passage.effective_date) > cutoff:
                continue
            score = lexical_score(question, passage.text)
            if score > 0:
                ranked.append((score, passage))
        ranked.sort(key=lambda x: (x[0], x[1].trust_tier == "primary", x[1].effective_date or ""), reverse=True)
        return [{"score": round(score, 4), "source_id": p.source_id, "title": p.title,
                 "domain": p.domain, "trust_tier": p.trust_tier, "effective_date": p.effective_date,
                 "chunk_id": p.chunk_id, "quote": safe_excerpt(p.text)} for score, p in ranked[:limit]]


def answer_from_evidence(question: str, passages: list[dict], min_score: float = 0.12) -> dict:
    selected = [p for p in passages if p["score"] >= min_score]
    if not selected:
        return {"status": "ABSTAINED", "answer": "No sufficiently relevant passage was found in the selected domain.", "sources": []}
    return {"status": "RETRIEVED", "answer": "Review these source passages before drawing a conclusion. The retrieval score is a ranking aid, not proof of entailment.", "sources": selected}
