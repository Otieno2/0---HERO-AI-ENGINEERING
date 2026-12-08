try:
    with open("missing.txt", encoding="utf-8") as f:
        print(f.read())
except FileNotFoundError:
    print("no such file")
except PermissionError:
    print("not allowed to read that")
