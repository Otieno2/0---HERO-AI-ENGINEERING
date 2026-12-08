class Counter:
    total = 0                    # CLASS attribute: shared by all instances

    def __init__(self, name):
        self.name = name          # INSTANCE attribute: per object
        Counter.total += 1

a = Counter("a")
b = Counter("b")
print(Counter.total)   # 2
print(a.name, b.name)  # a b
