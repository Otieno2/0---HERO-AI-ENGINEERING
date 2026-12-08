from __future__ import annotations

import argparse
import json
from pathlib import Path

from domain_rag.core import DomainIndex, answer_from_evidence


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Domain-aware local document retrieval.")
    sub = parser.add_subparsers(dest="command", required=True)
    ingest = sub.add_parser("ingest")
    ingest.add_argument("--corpus", type=Path, required=True)
    ingest.add_argument("--metadata", type=Path, required=True)
    ingest.add_argument("--index", type=Path, default=Path("data/domain_index.json"))
    ask = sub.add_parser("ask")
    ask.add_argument("--question", required=True)
    ask.add_argument("--domain")
    ask.add_argument("--as-of")
    ask.add_argument("--include-archive", action="store_true")
    ask.add_argument("--demo", action="store_true", help="Explicitly use deterministic retrieval-only mode")
    ask.add_argument("--index", type=Path, default=Path("data/domain_index.json"))
    args = parser.parse_args(argv)
    index = DomainIndex(args.index)
    if args.command == "ingest":
        count = index.ingest(args.corpus, args.metadata)
        print(f"Indexed {count} passages into {args.index}")
        return 0
    results = index.retrieve(args.question, domain=args.domain, as_of=args.as_of, include_archive=args.include_archive)
    print(json.dumps(answer_from_evidence(args.question, results), indent=2, ensure_ascii=False))
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
