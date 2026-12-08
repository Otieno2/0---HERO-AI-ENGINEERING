class Truncate(Processor):
    def __init__(self, limit):
        self.limit = limit

    def process(self, text):
        if len(text) <= self.limit:
            return text
        return text[:self.limit].rstrip() + "..."


pipe.process           # unchanged
print(Pipeline([CollapseWhitespace(), RemovePunctuation(),
                RedactWords({"secret"}), Truncate(20)]).process(text))
