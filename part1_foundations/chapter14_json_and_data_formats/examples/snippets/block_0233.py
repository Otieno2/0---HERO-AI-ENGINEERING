import json
from pathlib import Path

path = Path("students.json")

students = [{"name": "Amina", "mark": 91}, {"name": "John", "mark": 78}]

with open(path, "w", encoding="utf-8") as f:
    json.dump(students, f, indent=2, ensure_ascii=False)
    f.write("\n")                      # a trailing newline: polite, and diff-friendly

with open(path, encoding="utf-8") as f:
    loaded = json.load(f)

print(len(loaded), loaded[0]["name"])
