student = ("Amina Yusuf", 21, "AI Engineering")
name, age, course = student        # unpacking
print(name)                        # Amina Yusuf

print(student[0])                  # indexable
student[1] = 22                    # TypeError: tuples are immutable
