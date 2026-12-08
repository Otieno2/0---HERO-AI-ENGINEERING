student = {
    "name": "Amina Yusuf",
    "age": 21,
    "course": "AI Engineering",
    "marks": [78, 91, 64],
}

print(student["name"])              # Amina Yusuf
print(student.get("email"))         # None  ← no error
print(student.get("email", "—"))    # —     ← default value
print("age" in student)             # True  ← tests KEYS, not values

student["email"] = "amina@example.com"   # add or overwrite
del student["age"]                        # remove a key
print(list(student.keys()))               # ['name', 'course', 'marks', 'email']
