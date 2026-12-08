from __future__ import annotations

import argparse
from pathlib import Path

from research_agent.core import demo_claims, load_sources, render_report, retrieve, verify_claims


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Build a source-aware report from local text and PDF sources.")
    parser.add_argument("question")
    parser.add_argument("--sources", type=Path, default=Path(__file__).resolve().parents[1] / "sample_papers")
    parser.add_argument("--demo", action="store_true", help="Create candidate claims from sample text only")
    parser.add_argument("--out", type=Path)
    args = parser.parse_args(argv)
    sources = load_sources(args.sources)
    retrieved = retrieve(sources, args.question)
    claims = demo_claims(sources) if args.demo else []
    verified, rejected = verify_claims(claims, sources)
    report = render_report(args.question, verified, rejected, retrieved)
    if args.out:
        args.out.parent.mkdir(parents=True, exist_ok=True)
        args.out.write_text(report, encoding="utf-8")
        print(f"Report written to {args.out}")
    else:
        print(report)
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
