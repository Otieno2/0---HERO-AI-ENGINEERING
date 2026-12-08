class Student:
    def __init__(self, name, marks):
        self.name = name
        self.marks = marks

    def average(self):
        return sum(self.marks) / len(self.marks)


amina = Student("Amina", [78, 91, 64])
print(amina.name)          # Amina
print(amina.average())     # 77.66666666666667
