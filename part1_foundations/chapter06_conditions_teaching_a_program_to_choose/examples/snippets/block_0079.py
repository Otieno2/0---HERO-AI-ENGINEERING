age = 21
is_student = True

if age >= 18 and is_student:
    print("adult student discount")

if age < 13 or age > 65:
    print("reduced fare")

if not is_student:
    print("full price")
