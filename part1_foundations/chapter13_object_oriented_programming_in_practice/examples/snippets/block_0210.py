class Document:
    def __init__(self, text):
        self.text = text

    def word_count(self):
        return len(self.text.split())

    def describe(self):
        return f"{type(self).__name__}: {self.word_count()} words"


class MarkdownDocument(Document):
    def __init__(self, text, title):
        super().__init__(text)          # run the parent's setup FIRST
        self.title = title

    def describe(self):                 # override
        return f"Markdown {self.title!r}: {self.word_count()} words"


print(Document("a b c").describe())                 # Document: 3 words
print(MarkdownDocument("a b c", "Notes").describe())  # Markdown 'Notes': 3 words
