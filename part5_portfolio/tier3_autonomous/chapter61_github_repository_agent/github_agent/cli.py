from __future__ import annotations

import argparse
from pathlib import Path

from github_agent.core import APPROVAL_PHRASE, apply_patch, check_patch, inspect_repository


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Bounded local repository inspection and reviewed patch helper.")
    sub = parser.add_subparsers(dest="command", required=True)
    inspect = sub.add_parser("inspect"); inspect.add_argument("repo", type=Path); inspect.add_argument("--max-files", type=int, default=80)
    validate = sub.add_parser("validate"); validate.add_argument("repo", type=Path); validate.add_argument("patch", type=Path)
    apply = sub.add_parser("apply"); apply.add_argument("repo", type=Path); apply.add_argument("patch", type=Path); apply.add_argument("--confirm", required=True)
    args = parser.parse_args(argv)
    if args.command == "inspect":
        files = inspect_repository(args.repo, max_files=args.max_files)
        for item in files: print(f"{item.path}\t{item.size}\t{item.sha256}")
        print(f"Inspected {len(files)} bounded text files; no files were modified.")
        return 0
    if args.command == "validate":
        ok, detail = check_patch(args.repo, args.patch)
        print(detail)
        return 0 if ok else 2
    if args.command == "apply":
        print(apply_patch(args.repo, args.patch, args.confirm))
        return 0
    return 2

if __name__ == "__main__":
    raise SystemExit(main())
