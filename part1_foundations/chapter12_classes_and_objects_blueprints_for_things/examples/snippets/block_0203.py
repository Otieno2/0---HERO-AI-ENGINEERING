class Student:
    def __init__(self, name):
        self.name = name

a = Student("Amina")
b = Student("Amina")

print(a == b)          # False: different objects, no __eq__ defined
print(a is b)          # False: different objects
print(isinstance(a, Student))   # True
