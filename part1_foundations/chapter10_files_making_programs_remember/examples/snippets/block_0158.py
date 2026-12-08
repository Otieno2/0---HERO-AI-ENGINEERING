with open("out.txt", "w", encoding="utf-8") as f:
    f.write("first line\n")
    f.write("second line\n")

with open("out.txt", "a", encoding="utf-8") as f:
    f.write("third line\n")
