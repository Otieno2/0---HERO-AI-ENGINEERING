import json

student = {
    "name": "Amina Yusuf",
    "course": "AI Engineering",
    "marks": [78, 91, 64, 88],
    "active": True,
    "mentor": None,
}

compact = json.dumps(student)
pretty = json.dumps(student, indent=2)
sorted_keys = json.dumps(student, indent=2, sort_keys=True)
unicode_kept = json.dumps({"city": "Nairobi", "note": "café"}, ensure_ascii=False)

print(compact)
print(pretty)
print(unicode_kept)
