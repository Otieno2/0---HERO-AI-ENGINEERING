from __future__ import annotations

import json
import re
from dataclasses import asdict, dataclass
from pathlib import Path
from typing import Iterable

from hero_common.jsonio import write_json_atomic
from hero_common.text import lexical_score, safe_excerpt

ALLOWED_EXTENSIONS = {".txt", ".md"}
MAX_UPLOAD_BYTES = 2_000_000


@dataclass(frozen=True)
class Passage:
    document: str
    chunk_id: str
    text: str


class DocumentService:
    def __init__(self, data_dir: Path, *, min_score: float = 0.2):
        self.data_dir = Path(data_dir)
        self.data_dir.mkdir(parents=True, exist_ok=True)
        self.index_path = self.data_dir / "passages.json"
        self.min_score = min_score
        self.passages: list[Passage] = []
        self._load()

    def _load(self) -> None:
        if not self.index_path.exists():
            return
        raw = json.loads(self.index_path.read_text(encoding="utf-8"))
        self.passages = [Passage(**item) for item in raw]

    def _save(self) -> None:
        write_json_atomic(self.index_path, [asdict(item) for item in self.passages])

    @staticmethod
    def _chunks(text: str, max_words: int = 140, overlap: int = 20) -> list[str]:
        tokens = text.split()
        if not tokens:
            return []
        step = max_words - overlap
        return [" ".join(tokens[i:i + max_words]) for i in range(0, len(tokens), step)]

    def add_document(self, filename: str, content: bytes) -> int:
        name = Path(filename).name
        suffix = Path(name).suffix.casefold()
        if suffix not in ALLOWED_EXTENSIONS:
            raise ValueError("Only .txt and .md files are supported")
        if len(content) > MAX_UPLOAD_BYTES:
            raise ValueError(f"File exceeds {MAX_UPLOAD_BYTES} bytes")
        try:
            text = content.decode("utf-8-sig")
        except UnicodeDecodeError as exc:
            raise ValueError("File must be UTF-8 text") from exc
        if not text.strip():
            raise ValueError("Document is empty")
        chunks = self._chunks(text)
        if not chunks:
            raise ValueError("No text could be extracted")
        self.passages = [p for p in self.passages if p.document != name]
        self.passages.extend(Passage(name, f"{name}#chunk-{i + 1}", value) for i, value in enumerate(chunks))
        self._save()
        return len(chunks)

    def list_documents(self) -> list[dict[str, int | str]]:
        counts: dict[str, int] = {}
        for item in self.passages:
            counts[item.document] = counts.get(item.document, 0) + 1
        return [{"filename": name, "chunks": count} for name, count in sorted(counts.items())]

    def ask(self, question: str, *, limit: int = 4) -> dict:
        if not question.strip():
            raise ValueError("Question must not be empty")
        ranked = sorted(
            ((lexical_score(question, p.text), p) for p in self.passages),
            key=lambda pair: pair[0], reverse=True,
        )[:limit]
        selected = [(score, p) for score, p in ranked if score >= self.min_score]
        if not selected:
            return {"status": "ABSTAINED", "answer": "I could not find enough matching evidence in the indexed documents.", "sources": []}
        sources = [{"source": p.document, "chunk_id": p.chunk_id, "quote": safe_excerpt(p.text)} for _, p in selected]
        answer = "The most relevant passages in your documents are listed below. Review the quoted context before relying on it."
        return {"status": "RETRIEVED", "answer": answer, "sources": sources}
