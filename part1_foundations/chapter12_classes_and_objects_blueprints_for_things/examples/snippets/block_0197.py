class Student:
    def __init__(self, name, marks):
        self.name = name
        self.marks = marks

    def __str__(self):
        return f"{self.name} ({len(self.marks)} marks)"

    def __repr__(self):
        return f"Student(name={self.name!r}, marks={self.marks!r})"

s = Student("Amina", [78, 91, 64])
print(s)          # Amina (3 marks)
print(repr(s))    # Student(name='Amina', marks=[78, 91, 64])
print([s])        # [Student(name='Amina', marks=[78, 91, 64])]
