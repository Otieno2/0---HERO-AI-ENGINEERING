def slugify(title):                       # pure
    return "-".join(title.lower().split())

def save_report(rows, path):              # impure: touches the disk
    with open(path, "w") as f:
        f.write(str(rows))
