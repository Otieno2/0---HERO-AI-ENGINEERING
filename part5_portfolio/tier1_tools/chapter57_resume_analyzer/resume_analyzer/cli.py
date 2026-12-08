from __future__ import annotations

import argparse
from pathlib import Path

from resume_analyzer.core import analyse_resume, extract_pdf_text, load_criteria, render_markdown


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Organise resume evidence against human-supplied criteria; no scoring.")
    parser.add_argument("resume", type=Path)
    parser.add_argument("criteria", type=Path)
    parser.add_argument("--demo", action="store_true")
    parser.add_argument("--out", type=Path)
    args = parser.parse_args(argv)
    if not args.resume.is_file() or not args.criteria.is_file():
        parser.error("Resume and criteria files must exist")
    if args.resume.suffix.casefold() == ".pdf":
        text = extract_pdf_text(args.resume)
    else:
        text = args.resume.read_text(encoding="utf-8")
    result, warnings = analyse_resume(text, load_criteria(args.criteria))
    output = render_markdown(result, warnings)
    if args.out:
        args.out.parent.mkdir(parents=True, exist_ok=True)
        args.out.write_text(output, encoding="utf-8")
        print(f"Evidence review saved to {args.out}")
    else:
        print(output)
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
