from dataclasses import dataclass


@dataclass
class Passage:
    source: str
    page: int | None
    text: str


def retrieve(question: str, limit: int) -> list[Passage]:
    """Return candidate passages. This example is a stub for a real retriever."""
    if not question.strip():
        raise ValueError("question must not be empty")

    if limit < 1:
        raise ValueError("limit must be positive")

    return []


def build_context(passages: list[Passage]) -> str:
    """Format passages for a later model call."""
    blocks = []

    for index, passage in enumerate(passages, start=1):
        blocks.append(
            f"[S{index}] {passage.source} — page {passage.page}\n"
            f"{passage.text}"
        )

    return "\n\n".join(blocks)
