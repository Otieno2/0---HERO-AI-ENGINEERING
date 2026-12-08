class Rectangle:
    def __init__(self, w, h):
        self.w, self.h = w, h
    def area(self):
        return self.w * self.h

class Square(Rectangle):           # "a square is a rectangle" — mathematically true
    def __init__(self, side):
        super().__init__(side, side)
    def set_width(self, w):        # ...but this breaks the contract
        self.w = w
        self.h = w                 # a square must stay square
