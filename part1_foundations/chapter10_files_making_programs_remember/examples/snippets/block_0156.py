# UTF-8 represents a Unicode code point using one to four bytes.
with open("notes.txt", "r", encoding="utf-8") as f:
    content = f.read()          # whole file as one string
