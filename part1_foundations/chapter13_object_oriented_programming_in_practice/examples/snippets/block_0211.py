class CollapseWhitespace:
    def process(self, text):
        return " ".join(text.split())

class Upper:
    def process(self, text):
        return text.upper()

class Shout:
    """Not a subclass of anything. Just has .process()."""
    def process(self, text):
        return text.upper() + "!!!"

for p in [CollapseWhitespace(), Upper(), Shout()]:
    print(p.process("  hello   world  "))
