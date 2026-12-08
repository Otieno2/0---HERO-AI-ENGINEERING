from __future__ import annotations

import argparse
import csv
import json
from pathlib import Path

from .core import Ticket, triage


def main() -> int:
    parser = argparse.ArgumentParser(description="Create explainable support-ticket triage suggestions")
    parser.add_argument("csv_file")
    args = parser.parse_args()
    with Path(args.csv_file).open(encoding="utf-8-sig", newline="") as handle:
        reader = csv.DictReader(handle)
        required = {"ticket_id", "subject", "description"}
        if not reader.fieldnames or not required.issubset(reader.fieldnames):
            parser.error("CSV must contain ticket_id, subject and description columns")
        results = [triage(Ticket(row["ticket_id"], row["subject"], row["description"])).to_dict()
                    for row in reader]
    print(json.dumps({"human_review_required": True, "suggestions": results}, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
