from __future__ import annotations

import argparse
from pathlib import Path

from meeting_summariser.core import extract_minutes, parse_transcript, render_markdown, validate_quotes


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Create evidence-linked meeting notes from VTT or text.")
    parser.add_argument("transcript", type=Path)
    parser.add_argument("--demo", action="store_true", help="Use deterministic extraction (the default)")
    parser.add_argument("--out", type=Path)
    args = parser.parse_args(argv)
    if not args.transcript.is_file():
        parser.error(f"Transcript not found: {args.transcript}")
    raw = args.transcript.read_text(encoding="utf-8")
    segments = parse_transcript(raw)
    minutes = extract_minutes(segments)
    warnings = validate_quotes(minutes, raw)
    output = render_markdown(minutes, warnings)
    if args.out:
        args.out.parent.mkdir(parents=True, exist_ok=True)
        args.out.write_text(output, encoding="utf-8")
        print(f"Notes written to {args.out}")
    else:
        print(output)
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
