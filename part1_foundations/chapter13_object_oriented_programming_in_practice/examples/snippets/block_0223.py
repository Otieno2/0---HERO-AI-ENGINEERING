"""A small, composable text-processing pipeline."""

from abc import ABC, abstractmethod


class Processor(ABC):
    """A single text transformation."""

    @abstractmethod
    def process(self, text: str) -> str:
        """Return the transformed text."""


class CollapseWhitespace(Processor):
    def process(self, text: str) -> str:
        return " ".join(text.split())


class RemovePunctuation(Processor):
    def __init__(self, chars: str = ".,!?;:"):
        self.table = str.maketrans("", "", chars)

    def process(self, text: str) -> str:
        return text.translate(self.table)


class RedactWords(Processor):
    def __init__(self, words):
        self.words = {w.lower() for w in words}

    def process(self, text: str) -> str:
        out = []
        for word in text.split():
            if word.lower() in self.words:
                out.append("[REDACTED]")
            else:
                out.append(word)
        return " ".join(out)


class Truncate(Processor):
    def __init__(self, limit: int):
        if limit <= 0:
            raise ValueError("limit must be positive")
        self.limit = limit

    def process(self, text: str) -> str:
        if len(text) <= self.limit:
            return text
        return text[: self.limit].rstrip() + "..."


class Upper(Processor):
    def process(self, text: str) -> str:
        return text.upper()


class Pipeline:
    def __init__(self, processors):
        self._processors = list(processors)

    def process(self, text: str) -> str:
        for p in self._processors:
            text = p.process(text)
        return text

    def __len__(self):
        return len(self._processors)

    def __iter__(self):
        return iter(self._processors)

    def __repr__(self):
        names = ", ".join(type(p).__name__ for p in self._processors)
        return f"Pipeline([{names}])"


class DuckRedactor:
    """Not a Processor subclass. Duck typing should accept it anyway."""

    def process(self, text: str) -> str:
        return text.replace("secret", "[REDACTED]")


def main():
    text = "  The  SECRET   plan,  is  simple!!  "

    base = Pipeline([
        CollapseWhitespace(),
        RemovePunctuation(),
        RedactWords({"secret"}),
    ])

    print("1:", base.process(text))

    with_truncate = Pipeline([
        CollapseWhitespace(),
        RemovePunctuation(),
        RedactWords({"secret"}),
        Truncate(20),
    ])
    print("2:", with_truncate.process(text))

    print("3:", len(base), "processors |", repr(base))

    duck_pipe = Pipeline([CollapseWhitespace(), Upper(), DuckRedactor()])
    print("4:", duck_pipe.process(text))

    assert base.process("one   two") == "one two"
    assert RemovePunctuation().process("a,b!") == "ab"
    assert RedactWords({"x"}).process("X y") == "[REDACTED] y"
    assert Truncate(5).process("abcdefg") == "abcde..."
    assert isinstance(base, Pipeline)
    print("all assertions passed")


if __name__ == "__main__":
    main()
