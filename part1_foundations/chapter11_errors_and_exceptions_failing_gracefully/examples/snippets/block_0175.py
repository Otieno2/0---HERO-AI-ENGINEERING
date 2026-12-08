def read_first_line(path):
    try:
        with open(path, encoding="utf-8") as f:
            return f.readline().strip()
    except FileNotFoundError:
        return None
    except PermissionError:
        print(f"no permission: {path}")
        return None
