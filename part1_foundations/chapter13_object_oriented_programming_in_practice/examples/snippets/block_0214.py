class Pipeline:
    def __init__(self, processors):
        self.processors = list(processors)

    def process(self, text):
        for p in self.processors:
            text = p.process(text)
        return text

    def __len__(self):
        return len(self.processors)
