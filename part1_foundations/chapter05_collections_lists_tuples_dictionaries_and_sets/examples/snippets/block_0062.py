result = marks.sort()
print(result)     # None  ← sort() changes the list and returns nothing
print(sorted(marks))   # [70, 78, 88, 91, 95]  ← sorted() returns a NEW list
