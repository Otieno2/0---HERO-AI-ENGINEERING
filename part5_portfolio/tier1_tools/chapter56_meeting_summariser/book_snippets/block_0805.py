from dataclasses import dataclass
import re


@dataclass(frozen=True)
class Segment:
    timestamp: str | None
    speaker: str | None
    text: str
    line_number: int


_TIME = re.compile(
    r"^(?P<start>(?:\d{2}:)?\d{2}:\d{2}(?:\.\d{1,3})?)\s+-->"
)
_LINE_TIME = re.compile(
    r"^\[(?P<time>(?:\d{2}:)?\d{2}:\d{2})\]\s*(?P<rest>.+)$"
)


def split_speaker(text: str):
    match = re.match(r"^([A-Za-z][A-Za-z0-9 _.-]{0,39}):\s*(.+)$", text)
    if match:
        return match.group(1).strip(), match.group(2).strip()
    return None, text.strip()
