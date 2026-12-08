def average(marks):
    """Return the mean of a list of marks, or None if the list is empty."""
    if not marks:
        return None
    total = 0
    for mark in marks:
        total = total + mark
    return total / len(marks)


def band(score):
    """Return a letter band for a numeric score."""
    if score is None:
        return "-"
    if score >= 70:
        return "A"
    if score >= 60:
        return "B"
    if score >= 50:
        return "C"
    return "F"


def summarise(students):
    """Return (average, top_name, top_average) across all students."""
    if not students:
        return None, None, None

    running_total = 0.0
    counted = 0
    top_name = None
    top_average = None

    for student in students:
        avg = average(student["marks"])
        if avg is None:
            continue
        running_total = running_total + avg
        counted = counted + 1
        if top_average is None or avg > top_average:
            top_average = avg
            top_name = student["name"]

    if counted == 0:
        return None, None, None
    return running_total / counted, top_name, top_average


students = [
    {"name": "Amina",  "marks": [78, 91, 64]},
    {"name": "John",   "marks": [55, 62, 49]},
    {"name": "Fatima", "marks": [88, 92, 95]},
]

for student in students:
    avg = average(student["marks"])
    print(f"{student['name']:<10}{avg:>9.2f}  {band(avg)}")

class_avg, top_name, top_avg = summarise(students)
print(f"Class average: {class_avg:.2f}")
print(f"Top student:   {top_name} ({top_avg:.2f})")
