from __future__ import annotations

import argparse
from pathlib import Path

from fine_tuning.data import deduplicate, load_jsonl, split_by_group, write_jsonl


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Validate, deduplicate and group-split instruction JSONL.")
    sub = parser.add_subparsers(dest="command", required=True)
    prep = sub.add_parser("prepare")
    prep.add_argument("input", type=Path)
    prep.add_argument("--out", type=Path, default=Path("data/prepared"))
    prep.add_argument("--validation-fraction", type=float, default=0.2)
    args = parser.parse_args(argv)
    rows = deduplicate(load_jsonl(args.input))
    train, valid = split_by_group(rows, args.validation_fraction)
    write_jsonl(train, args.out / "train.jsonl")
    write_jsonl(valid, args.out / "validation.jsonl")
    print(f"Prepared {len(rows)} unique rows: {len(train)} train, {len(valid)} validation")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
