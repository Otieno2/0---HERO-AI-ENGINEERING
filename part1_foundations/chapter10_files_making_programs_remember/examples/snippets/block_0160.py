from pathlib import Path

data_dir = Path("data")
data_dir.mkdir(exist_ok=True)          # create if missing, no error if present

file_path = data_dir / "notes.txt"     # the / operator joins paths
print(file_path)                       # data/notes.txt

with open(file_path, "w", encoding="utf-8") as f:
    f.write("hello\n")

print(file_path.exists())              # True
print(file_path.suffix)                # .txt
print(file_path.stem)                  # notes
print(file_path.parent)                # data
print(file_path.stat().st_size)        # 6  (bytes)

for p in data_dir.glob("*.txt"):       # find files by pattern
    print(p.name)
