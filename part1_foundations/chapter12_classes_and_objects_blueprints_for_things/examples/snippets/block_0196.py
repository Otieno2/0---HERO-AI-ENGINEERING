class Student:
    def __init__(self, name, marks):
        self.name = name
        self.marks = marks

    def average(self):
        """Return this student's mean mark."""
        return sum(self.marks) / len(self.marks)

    def passed(self, pass_mark=50):
        """Return True if the average meets the pass mark."""
        return self.average() >= pass_mark

    def add_mark(self, mark):
        """Record an additional mark."""
        self.marks.append(mark)
