def append_record(path, record):
    with open(path, "a", encoding="utf-8") as f:
        f.write(json.dumps(record, ensure_ascii=False) + "\n")

import sys


def read_records(path):
    """Yield valid JSON records; report malformed lines and continue."""
    with open(path, encoding="utf-8") as f:
        for line_number, line in enumerate(f, start=1):
            line = line.strip()
            if not line:
                continue
            try:
                yield json.loads(line)
            except json.JSONDecodeError as err:
                print(
                    f"Skipping invalid JSON on line {line_number}: {err}",
                    file=sys.stderr,
                )
