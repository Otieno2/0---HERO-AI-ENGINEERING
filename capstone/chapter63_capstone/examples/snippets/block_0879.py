from dataclasses import dataclass


@dataclass
class Evidence:
    text: str
    source: str
    score: float


def select_evidence(
    question: str,
    candidates: list[Evidence],
    minimum_score: float = 0.35,
) -> list[Evidence]:
    if not question.strip():
        raise ValueError("Question must not be empty.")

    selected = [
        item for item in candidates
        if item.score >= minimum_score
    ]

    return sorted(
        selected,
        key=lambda item: item.score,
        reverse=True,
    )


if __name__ == "__main__":
    sample = [
        Evidence("A vector stores numerical representations.", "notes.md", 0.82),
        Evidence("The library opens at nine.", "notice.txt", 0.18),
    ]

    results = select_evidence("What is a vector?", sample)

    for result in results:
        print(f"{result.source}: {result.text} ({result.score:.2f})")
