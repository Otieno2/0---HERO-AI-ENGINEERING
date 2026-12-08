total = 0
while True:
    text = input("Add a number (or 'done'): ").strip()
    if text.lower() == "done":
        break
    total = total + float(text)
print("Total:", total)
