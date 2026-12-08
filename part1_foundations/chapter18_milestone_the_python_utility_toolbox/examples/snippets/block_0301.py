"""CSV <-> JSON conversion. Adapter layer: touches files."""

import csv
import json
from pathlib import Path


def read_csv(path: Path):
    """Read a CSV with a header row into a list of dicts (all values are strings)."""
    with open(path, encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def write_json(path: Path, records):
    with open(path, "w", encoding="utf-8") as f:
        json.dump(records, f, indent=2, ensure_ascii=False)
        f.write("\n")


def read_json(path: Path):
    with open(path, encoding="utf-8") as f:
        data = json.load(f)
    if not isinstance(data, list) or not all(isinstance(r, dict) for r in data):
        raise ValueError("expected a JSON array of objects")
    return data


def write_csv(path: Path, records):
    if not records:
        raise ValueError("cannot write a CSV with no records")
    with open(path, "w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=list(records[0].keys()))
        writer.writeheader()
        writer.writerows(records)
