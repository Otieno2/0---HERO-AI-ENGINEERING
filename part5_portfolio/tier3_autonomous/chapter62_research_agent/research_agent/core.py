from __future__ import annotations

import json
import re
from dataclasses import asdict, dataclass
from pathlib import Path

from hero_common.text import normalise, lexical_score, safe_excerpt


@dataclass(frozen=True)
class SourcePage:
    source_id: str
    title: str
    path: str
    page: int
    section: str
    text: str


def load_sources(folder: Path) -> list[SourcePage]:
    pages = []
    for path in sorted(Path(folder).rglob("*")):
        if not path.is_file(): continue
        suffix = path.suffix.casefold()
        relative = path.relative_to(folder).as_posix()
        if suffix in {".txt", ".md"}:
            text = path.read_text(encoding="utf-8")
            for page_no, block in enumerate(re.split(r"\n\s*\n", text), 1):
                if block.strip():
                    pages.append(SourcePage(path.stem.upper(), path.stem, relative, page_no, "Text block", block.strip()))
        elif suffix == ".pdf":
            try:
                from pypdf import PdfReader
            except ImportError as exc:
                raise RuntimeError("Install pypdf to extract PDF files") from exc
            reader = PdfReader(str(path))
            for page_no, page in enumerate(reader.pages, 1):
                text = page.extract_text() or ""
                if text.strip():
                    pages.append(SourcePage(path.stem.upper(), path.stem, relative, page_no, "PDF page", text.strip()))
    return pages


def retrieve(source_pages: list[SourcePage], question: str, limit: int = 8) -> list[SourcePage]:
    if not question.strip(): raise ValueError("Question cannot be empty")
    ranked = [(lexical_score(question, page.text), page) for page in source_pages]
    ranked = [(score, page) for score, page in ranked if score > 0]
    ranked.sort(key=lambda item: item[0], reverse=True)
    return [page for _, page in ranked[:limit]]


def verify_claims(candidates: list[dict], source_pages: list[SourcePage]) -> tuple[list[dict], list[dict]]:
    verified, rejected = [], []
    for index, item in enumerate(candidates):
        source_id = str(item.get("source_id", ""))
        quote = str(item.get("quote", ""))
        page_no = item.get("page")
        matches = [p for p in source_pages if p.source_id == source_id and p.page == page_no]
        match = next((p for p in matches if quote and normalise(quote) in normalise(p.text)), None)
        if match is None:
            rejected.append({"index": index, "reason": "source, page or exact quotation could not be verified", "candidate": item})
        else:
            verified.append({"claim": str(item.get("claim", "")).strip(), "source_id": source_id,
                             "title": match.title, "path": match.path, "page": match.page,
                             "section": match.section, "quote": quote.strip()})
    return verified, rejected


def demo_claims(source_pages: list[SourcePage]) -> list[dict]:
    for page in source_pages:
        if "retrieval" in page.text.casefold() and "faithfulness" in page.text.casefold():
            quote = next((sentence.strip() for sentence in re.split(r"(?<=[.!?])\s+", page.text)
                          if "retrieval" in sentence.casefold() and "faithfulness" in sentence.casefold()), "")
            if quote:
                return [{"claim": "This passage discusses the relationship between retrieval and answer faithfulness.",
                         "source_id": page.source_id, "page": page.page, "quote": quote}]
    return []


def render_report(question: str, verified: list[dict], rejected: list[dict], retrieved: list[SourcePage]) -> str:
    lines = ["# Research evidence report", "", f"**Question:** {question}", "", "> Verification confirms exact quote presence only. It does not establish logical support or correctness.", "", "## Verified quote matches", ""]
    if verified:
        for item in verified:
            lines += [f"### {item['claim']}", "", f"Source: `{item['source_id']}` — {item['title']}, page {item['page']} ({item['path']})", "", f"> {item['quote']}", ""]
    else:
        lines.append("No candidate claim passed exact source/page/quote verification.")
    lines += ["## Rejected candidates", ""]
    lines += [f"- Candidate {item['index']}: {item['reason']}" for item in rejected] or ["- None."]
    lines += ["", "## Retrieved passages", ""]
    lines += [f"- `{p.source_id}` p.{p.page} — {p.title}: {safe_excerpt(p.text, 220)}" for p in retrieved] or ["- No passages matched the query."]
    return "\n".join(lines) + "\n"
