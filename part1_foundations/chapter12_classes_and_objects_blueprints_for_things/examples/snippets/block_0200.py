class Basket:
    items = []                   # BUG: one list shared by every basket

    def add(self, item):
        self.items.append(item)

b1, b2 = Basket(), Basket()
b1.add("apple")
print(b2.items)                  # ['apple']  ← not what anyone wanted
