from __future__ import annotations

import re
from dataclasses import dataclass
from pathlib import Path


@dataclass(frozen=True)
class Segment:
    timestamp: str | None
    speaker: str | None
    text: str
    line_number: int


_TIME = re.compile(r"^(?P<start>(?:\d{2}:)?\d{2}:\d{2}(?:\.\d{1,3})?)\s+-->")
_LINE_TIME = re.compile(r"^\[(?P<time>(?:\d{2}:)?\d{2}:\d{2})\]\s*(?P<rest>.+)$")
_SPEAKER = re.compile(r"^([A-Za-z][A-Za-z0-9 _.-]{0,39}):\s*(.+)$")


def split_speaker(text: str) -> tuple[str | None, str]:
    match = _SPEAKER.match(text.strip())
    if match:
        return match.group(1).strip(), match.group(2).strip()
    return None, text.strip()


def parse_transcript(text: str) -> list[Segment]:
    segments: list[Segment] = []
    current_time: str | None = None
    for number, raw in enumerate(text.splitlines(), 1):
        line = raw.strip().lstrip("\ufeff")
        if not line or line.upper() == "WEBVTT" or line.isdigit():
            continue
        timing = _TIME.match(line)
        if timing:
            current_time = timing.group("start")
            continue
        line_time = _LINE_TIME.match(line)
        if line_time:
            current_time = line_time.group("time")
            line = line_time.group("rest")
        if "-->" in line and re.match(r"^\d{2}:\d{2}", line):
            continue
        speaker, spoken = split_speaker(line)
        if spoken:
            segments.append(Segment(current_time, speaker, spoken, number))
    return segments


def extract_minutes(segments: list[Segment]) -> dict:
    decisions = []
    actions = []
    questions = []
    seen_quotes: set[str] = set()
    for segment in segments:
        lower = segment.text.casefold()
        quote_key = " ".join(segment.text.casefold().split())
        if quote_key in seen_quotes:
            continue
        if any(term in lower for term in ("we agreed", "it is decided", "we decided", "decision is")):
            decisions.append({"text": segment.text, "evidence_quote": segment.text, "timestamp": segment.timestamp})
            seen_quotes.add(quote_key)
        if re.search(r"\b(i will|i'll|we will|i can|i'll take|i can take)\b", lower):
            actions.append({"task": segment.text, "owner": segment.speaker, "due_date": None,
                            "evidence_quote": segment.text, "timestamp": segment.timestamp})
            seen_quotes.add(quote_key)
        if segment.text.endswith("?"):
            questions.append({"question": segment.text, "evidence_quote": segment.text, "timestamp": segment.timestamp})
            seen_quotes.add(quote_key)
    overview = " ".join(s.text for s in segments[:3])
    return {"overview": overview, "decisions": decisions, "action_items": actions,
            "open_questions": questions, "uncertainties": [], "evidence_checked": True}


def validate_quotes(result: dict, transcript: str) -> list[str]:
    normal = " ".join(transcript.casefold().split())
    warnings = []
    for collection in ("decisions", "action_items", "open_questions"):
        for index, item in enumerate(result.get(collection, [])):
            quote = item.get("evidence_quote", "")
            if not quote or " ".join(quote.casefold().split()) not in normal:
                warnings.append(f"{collection}[{index}] quote was not found in the transcript")
    return warnings


def render_markdown(minutes: dict, warnings: list[str]) -> str:
    lines = ["# Meeting notes", "", "## Overview", "", minutes.get("overview", "No overview available."), "", "## Decisions", ""]
    lines += [f"- {x['text']} — evidence: “{x['evidence_quote']}”" for x in minutes.get("decisions", [])] or ["- No decision was extracted."]
    lines += ["", "## Action items", ""]
    lines += [f"- {x['task']} (owner: {x.get('owner') or 'not stated'}; due: {x.get('due_date') or 'not stated'}) — evidence: “{x['evidence_quote']}”" for x in minutes.get("action_items", [])] or ["- No action item was extracted."]
    lines += ["", "## Open questions", ""]
    lines += [f"- {x['question']}" for x in minutes.get("open_questions", [])] or ["- None extracted."]
    lines += ["", "## Verification", "", "- Quote presence is checked against the transcript.", "- Human review is still required to confirm that each quote supports its label."]
    if warnings:
        lines += ["", "## Warnings", ""] + [f"- {w}" for w in warnings]
    return "\n".join(lines) + "\n"
