students = [
    {"name": "Amina",  "marks": [78, 91, 64]},
    {"name": "John",   "marks": [55, 62, 49]},
    {"name": "Fatima", "marks": [88, 92, 95]},
]

print(f"{'STUDENT':<10}{'AVERAGE':>9}  {'BAND':<5}")
print("-" * 28)

class_total = 0.0
class_count = 0
best_name = ""
best_average = -1.0

for student in students:
    total = 0
    for mark in student["marks"]:
        total = total + mark
    average = total / len(student["marks"])

    if average >= 70:
        band = "A"
    elif average >= 60:
        band = "B"
    elif average >= 50:
        band = "C"
    else:
        band = "F"

    print(f"{student['name']:<10}{average:>9.2f}  {band:<5}")

    class_total = class_total + average
    class_count = class_count + 1

    if average > best_average:
        best_average = average
        best_name = student["name"]

print("-" * 28)
print(f"Class average: {class_total / class_count:.2f}")
print(f"Top student:   {best_name} ({best_average:.2f})")
