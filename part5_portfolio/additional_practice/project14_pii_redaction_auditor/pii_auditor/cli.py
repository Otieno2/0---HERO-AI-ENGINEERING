from __future__ import annotations

import argparse
from collections import Counter
import json
from pathlib import Path

from .core import redact_text


def main() -> int:
    parser = argparse.ArgumentParser(description="Scan and redact a few common sensitive-text patterns")
    parser.add_argument("input_file")
    parser.add_argument("--output")
    args = parser.parse_args()
    text = Path(args.input_file).read_text(encoding="utf-8")
    redacted, findings = redact_text(text)
    if args.output:
        Path(args.output).write_text(redacted, encoding="utf-8")
    else:
        print(redacted)
    print(json.dumps({"finding_count": len(findings),
                      "counts_by_type": dict(Counter(item.kind for item in findings))}, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
