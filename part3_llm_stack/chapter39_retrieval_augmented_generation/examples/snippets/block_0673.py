from dataclasses import dataclass


@dataclass
class Passage:
    label: str
    text: str
    source: str
    page: int | None


def pack_evidence(passages: list[Passage], max_chars: int) -> list[Passage]:
    """Keep ranked passages until the rough character budget is full.

    This is a demonstration guardrail, not a token counter. Replace it with
    a model-specific tokenizer when one is available.
    """
    selected = []
    used = 0
    seen = set()

    for passage in passages:
        key = (passage.source, passage.page, passage.text.strip())
        if key in seen:
            continue

        cost = len(passage.text) + len(passage.label) + 32
        if used + cost > max_chars:
            continue

        selected.append(passage)
        seen.add(key)
        used += cost

    return selected
