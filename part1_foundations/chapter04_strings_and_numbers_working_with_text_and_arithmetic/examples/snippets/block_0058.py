records = [
    "   amina   yusuf , 21 , ai engineering  ",
    "john  okoro,19, machine learning",
    "  fatima al-hassan ,  24 ,data science ",
]

print(f"{'NAME':<20}{'AGE':>4}  {'COURSE':<20}")
print("-" * 46)

for raw in records:
    parts = raw.split(",")
    name = " ".join(parts[0].split())
    age = int(parts[1].strip())
    course = " ".join(parts[2].split()).title()
    print(f"{name:<20}{age:>4}  {course:<20}")

print("-" * 46)
print(f"{len(records)} records")
