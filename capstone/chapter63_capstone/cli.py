from __future__ import annotations

import argparse
from pathlib import Path

from chapter63_capstone.core import load_text_files, select_evidence


def main(argv=None):
    parser = argparse.ArgumentParser(description="Chapter 63 local evidence-retrieval capstone starter")
    parser.add_argument("question")
    parser.add_argument("--data", type=Path, default=Path("capstone/data/sample_notes"))
    args = parser.parse_args(argv)
    results = select_evidence(args.question, load_text_files(args.data))
    if not results:
        print("ABSTAINED: no matching evidence found")
    for item in results:
        print(f"[{item.source}] score={item.score:.2f}\n{item.text}\n")
    return 0

if __name__ == "__main__": raise SystemExit(main())
