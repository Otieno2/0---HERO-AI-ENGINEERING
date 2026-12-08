# Nested — correct but hard to read
if user is not None:
    if user.get("active"):
        if user.get("age", 0) >= 18:
            print("access granted")

# Guard clauses — flat, and the happy path is obvious
if user is None:
    print("no user")
elif not user.get("active"):
    print("inactive account")
elif user.get("age", 0) < 18:
    print("too young")
else:
    print("access granted")
