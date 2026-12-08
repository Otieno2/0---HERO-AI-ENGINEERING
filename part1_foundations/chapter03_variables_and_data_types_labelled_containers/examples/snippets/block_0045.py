student_name = "Amina Yusuf"
course = "AI Engineering"
age = 21
marks = [78, 91, 64, 88]          # a list — formally introduced in Chapter 5

total = 0
for mark in marks:                 # a loop — formally introduced in Chapter 7
    total = total + mark

count = len(marks)
average = total / count

print("=" * 34)
print("STUDENT RECORD")
print("=" * 34)
print("Name:   ", student_name)
print("Course: ", course)
print("Age:    ", age)
print("Marks:  ", marks)
print("Average:", round(average, 2))
print("Passed: ", average >= 50)
print("=" * 34)
