def ask_number(prompt):
    while True:
        raw = input(prompt)
        try:
            return float(raw)
        except ValueError:
            print(f"  {raw!r} is not a number. Try again.")


total = 0.0
for i in range(3):
    total = total + ask_number(f"Number {i + 1}: ")
print("Total:", total)
