from __future__ import annotations

import argparse
import json
from pathlib import Path

from .core import evaluate_dataset


def main() -> int:
    parser = argparse.ArgumentParser(description="Evaluate retrieval rankings against relevance labels")
    parser.add_argument("dataset", help="JSON file with queries/relevant/retrieved values")
    parser.add_argument("--k", type=int, default=5)
    args = parser.parse_args()
    raw = json.loads(Path(args.dataset).read_text(encoding="utf-8"))
    summary = evaluate_dataset(raw["queries"], k=args.k)
    print(json.dumps(summary.to_dict(), indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
