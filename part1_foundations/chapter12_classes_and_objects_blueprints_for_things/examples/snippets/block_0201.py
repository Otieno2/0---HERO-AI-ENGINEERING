class Basket:
    def __init__(self):
        self.items = []          # new list per instance

    def add(self, item):
        self.items.append(item)
