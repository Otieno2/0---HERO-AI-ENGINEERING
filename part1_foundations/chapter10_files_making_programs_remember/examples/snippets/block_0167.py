from pathlib import Path

source = Path("messy.txt")
source.write_text("  alpha , 1 \n\n beta,2\n   \ngamma , 3\n", encoding="utf-8")

cleaned = []
for line in source.read_text(encoding="utf-8").splitlines():
    if not line.strip():
        continue
    parts = [p.strip() for p in line.split(",")]
    cleaned.append(parts)

with open("clean.txt", "w", encoding="utf-8") as f:
    for name, value in cleaned:
        f.write(f"{name},{value}\n")

print(f"kept {len(cleaned)} of 5 lines")
print(Path("clean.txt").read_text(encoding="utf-8"))
