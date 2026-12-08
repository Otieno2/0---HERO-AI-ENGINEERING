import csv
from collections import Counter
from pathlib import Path

LOG = Path("access.log")
SUMMARY = Path("summary.csv")
REPORT = Path("report.txt")

SAMPLE = """2024-05-01 GET /index.html 200
2024-05-01 POST /api/items 201
2024-05-02 GET /missing 404
2024-05-02 GET /api/items 200
2024-05-03 POST /api/items 500
"""


def ensure_sample(path: Path) -> None:
    if not path.exists():
        path.write_text(SAMPLE, encoding="utf-8")


def parse(path: Path):
    """Return a list of (date, method, path, status) tuples."""
    records = []
    skipped = 0
    with open(path, encoding="utf-8") as f:
        for line in f:
            parts = line.split()
            if len(parts) != 4:
                skipped += 1
                continue
            date, method, route, status = parts
            records.append((date, method, route, int(status)))
    return records, skipped


def summarise(records):
    per_day = Counter(r[0] for r in records)
    per_status = Counter(r[3] for r in records)
    errors = sum(1 for r in records if r[3] >= 400)
    return per_day, per_status, errors


def main():
    ensure_sample(LOG)
    records, skipped = parse(LOG)
    per_day, per_status, errors = summarise(records)

    print(f"Parsed {len(records)} lines (skipped {skipped})")

    print("Requests per day:")
    for day in sorted(per_day):
        print(f"  {day}  {per_day[day]}")

    print("Status counts:")
    for status in sorted(per_status):
        print(f"  {status}  {per_status[status]}")

    error_rate = errors / len(records) * 100
    print(f"Error rate: {error_rate:.1f}%")

    with open(SUMMARY, "w", encoding="utf-8", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["date", "requests"])
        for day in sorted(per_day):
            writer.writerow([day, per_day[day]])

    lines = [
        "ACCESS LOG REPORT",
        f"total requests: {len(records)}",
        f"error rate: {error_rate:.1f}%",
        "status counts: " + ", ".join(f"{s}={c}" for s, c in sorted(per_status.items())),
    ]
    REPORT.write_text("\n".join(lines) + "\n", encoding="utf-8")

    print(f"Wrote {SUMMARY} and {REPORT}")


if __name__ == "__main__":
    main()
