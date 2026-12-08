raw = "   amina   yusuf , 21 , ai engineering  "

parts = raw.split(",")
name = parts[0].strip()
age = int(parts[1].strip())
course = parts[2].strip()

name = " ".join(name.split())          # collapse repeated spaces
course = course.title()

print(f"Name:   {name}")
print(f"Age:    {age} ({type(age).__name__})")
print(f"Course: {course}")
