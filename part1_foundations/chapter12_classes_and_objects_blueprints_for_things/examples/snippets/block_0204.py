import math

class Vector2:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def __add__(self, other):
        return Vector2(self.x + other.x, self.y + other.y)

    def __mul__(self, k):
        return Vector2(self.x * k, self.y * k)

    def magnitude(self):
        return math.sqrt(self.x ** 2 + self.y ** 2)

    def __repr__(self):
        return f"Vector2({self.x}, {self.y})"


v = Vector2(3, 4)
print(v)                        # Vector2(3, 4)
print(v.magnitude())            # 5.0
print(v + Vector2(1, 2))        # Vector2(4, 6)
print(v * 2)                    # Vector2(6, 8)
