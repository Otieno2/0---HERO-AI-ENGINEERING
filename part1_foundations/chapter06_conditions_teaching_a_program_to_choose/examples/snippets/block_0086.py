age_text = input("Age: ").strip()
student_text = input("Student? (y/n): ").strip().lower()

age = int(age_text)
is_student = student_text == "y"

if age < 0 or age > 120:
    print("Please enter a realistic age.")
elif age < 5:
    price, reason = 0.00, "infant (free)"
elif age < 18:
    price, reason = 8.00, "child rate"
elif age >= 65:
    price, reason = 10.00, "senior rate"
elif is_student:
    price, reason = 12.00, "adult student rate"
else:
    price, reason = 15.00, "standard adult"

print()
print("TICKET DESK")
print("-" * 28)
print(f"Age:     {age}")
print(f"Student: {'yes' if is_student else 'no'}")
print(f"Price:   {price:.2f}")
print(f"Reason:  {reason}")
