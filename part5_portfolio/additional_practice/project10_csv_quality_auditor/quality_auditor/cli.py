from __future__ import annotations

import argparse
import json

from .core import audit_csv


def parse_range(value: str) -> tuple[str, tuple[float, float]]:
    try:
        column, minimum, maximum = value.split(":", 2)
        low, high = float(minimum), float(maximum)
    except ValueError as exc:
        raise argparse.ArgumentTypeError("range must be COLUMN:MIN:MAX") from exc
    if not column or low > high:
        raise argparse.ArgumentTypeError("range needs a column and MIN <= MAX")
    return column, (low, high)


def main() -> int:
    parser = argparse.ArgumentParser(description="Audit a CSV without modifying it")
    parser.add_argument("csv_file")
    parser.add_argument("--required", default="", help="comma-separated required columns")
    parser.add_argument("--unique", default="", help="comma-separated unique-key columns")
    parser.add_argument("--case-insensitive-unique", default="",
                        help="unique-key columns whose values should be case-folded, such as email")
    parser.add_argument("--range", action="append", type=parse_range, default=[], dest="ranges",
                        metavar="COLUMN:MIN:MAX")
    args = parser.parse_args()
    ranges = dict(args.ranges)
    report = audit_csv(args.csv_file,
                       required_columns=[x for x in args.required.split(",") if x],
                       unique_columns=[x for x in args.unique.split(",") if x],
                       case_insensitive_unique_columns=[x for x in args.case_insensitive_unique.split(",") if x],
                       numeric_ranges=ranges)
    print(json.dumps(report.to_dict(), indent=2))
    return 0 if report.passed else 1


if __name__ == "__main__":
    raise SystemExit(main())
