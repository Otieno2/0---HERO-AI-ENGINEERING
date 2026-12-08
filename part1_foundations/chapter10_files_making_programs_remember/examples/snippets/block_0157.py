with open("notes.txt", encoding="utf-8") as f:
    text = f.read()             # one big string

with open("notes.txt", encoding="utf-8") as f:
    lines = f.readlines()       # list of lines, newlines included

with open("notes.txt", encoding="utf-8") as f:
    for line in f:              # streaming: one line at a time
        print(line.rstrip())
