with open("out.txt", "w", encoding="utf-8") as f:
    for row in ["a", "b", "c"]:
        print(row, file=f)         # adds newline automatically
