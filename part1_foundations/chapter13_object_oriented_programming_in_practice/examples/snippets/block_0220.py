from abc import ABC, abstractmethod


class Processor(ABC):
    @abstractmethod
    def process(self, text: str) -> str:
        """Return the transformed text."""


class CollapseWhitespace(Processor):
    def process(self, text):
        return " ".join(text.split())


class RemovePunctuation(Processor):
    def __init__(self, chars=".,!?;:"):
        self.table = str.maketrans("", "", chars)

    def process(self, text):
        return text.translate(self.table)


class RedactWords(Processor):
    def __init__(self, words):
        self.words = {w.lower() for w in words}

    def process(self, text):
        out = []
        for word in text.split():
            if word.lower() in self.words:
                out.append("[REDACTED]")
            else:
                out.append(word)
        return " ".join(out)


class Pipeline:
    def __init__(self, processors):
        self.processors = list(processors)

    def process(self, text):
        for p in self.processors:
            text = p.process(text)
        return text


text = "  The  SECRET   plan,  is  simple!!  "
pipe = Pipeline([CollapseWhitespace(), RemovePunctuation(), RedactWords({"secret"})])
print(pipe.process(text))
