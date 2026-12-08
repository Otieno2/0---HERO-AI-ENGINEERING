from __future__ import annotations

import argparse
from pathlib import Path

from email_assistant.core import create_draft, parse_email


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Prepare an email reply draft; never sends mail.")
    parser.add_argument("message", type=Path, help="Exported .eml message")
    parser.add_argument("--goal", required=True, help="What the reply should accomplish")
    parser.add_argument("--tone", default="professional and warm")
    parser.add_argument("--demo", action="store_true", help="Use deterministic offline draft")
    parser.add_argument("--model", help="Ollama model; enables local model generation")
    parser.add_argument("--out", type=Path, help="Write draft to this path instead of stdout")
    args = parser.parse_args(argv)
    if not args.message.is_file():
        parser.error(f"Message file does not exist: {args.message}")
    email = parse_email(args.message.read_bytes())
    draft = create_draft(email, args.goal, args.tone, use_model=not args.demo, model=args.model)
    if args.out:
        args.out.parent.mkdir(parents=True, exist_ok=True)
        args.out.write_text(draft + "\n", encoding="utf-8")
        print(f"Draft saved to {args.out}")
    else:
        print(draft)
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
