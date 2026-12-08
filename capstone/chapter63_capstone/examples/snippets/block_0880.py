from pathlib import Path


def load_text_files(folder: Path) -> list[tuple[str, str]]:
    records = []

    for path in sorted(folder.glob("*.txt")):
        text = path.read_text(encoding="utf-8")
        if text.strip():
            records.append((path.name, text))

    return records


def keyword_search(
    question: str,
    records: list[tuple[str, str]],
) -> list[tuple[str, int]]:
    words = {word.lower() for word in question.split() if word.strip()}
    ranked = []

    for filename, content in records:
        lowered = content.lower()
        score = sum(1 for word in words if word in lowered)
        ranked.append((filename, score))

    return sorted(ranked, key=lambda item: item[1], reverse=True)


if __name__ == "__main__":
    documents = load_text_files(Path("data/sample_notes"))
    for filename, score in keyword_search("vector database", documents):
        print(filename, score)
