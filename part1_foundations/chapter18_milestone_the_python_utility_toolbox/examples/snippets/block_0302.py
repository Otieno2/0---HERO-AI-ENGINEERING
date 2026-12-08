"""Command-line interface: the only module that prints."""

import argparse
import logging
from pathlib import Path

from . import __version__
from .convert import read_csv, read_json, write_csv, write_json
from .dedupe import unique_lines
from .textstats import char_count, line_count, top_words, word_count

logger = logging.getLogger(__name__)


def build_parser():
    parser = argparse.ArgumentParser(prog="toolbox", description="Text and data utilities.")
    parser.add_argument("--version", action="version", version=f"toolbox {__version__}")
    parser.add_argument("-v", "--verbose", action="store_true", help="debug logging")
    sub = parser.add_subparsers(dest="command", required=True)

    p_stats = sub.add_parser("stats", help="text statistics")
    p_stats.add_argument("path")

    p_c2j = sub.add_parser("csv2json", help="convert CSV to JSON")
    p_c2j.add_argument("src")
    p_c2j.add_argument("dst")

    p_j2c = sub.add_parser("json2csv", help="convert JSON array to CSV")
    p_j2c.add_argument("src")
    p_j2c.add_argument("dst")

    p_ded = sub.add_parser("dedupe", help="remove duplicate lines")
    p_ded.add_argument("path")
    p_ded.add_argument("--out", default=None)

    return parser


def main(argv=None):
    args = build_parser().parse_args(argv)
    logging.basicConfig(level=logging.DEBUG if args.verbose else logging.WARNING,
                        format="%(levelname)s %(name)s: %(message)s")

    try:
        if args.command == "stats":
            text = Path(args.path).read_text(encoding="utf-8")
            logger.debug("read %d chars from %s", len(text), args.path)
            print(f"lines: {line_count(text)}")
            print(f"words: {word_count(text)}")
            print(f"chars: {char_count(text)}")
            tops = ", ".join(f"{w} ({c})" for w, c in top_words(text))
            print(f"top: {tops}")

        elif args.command == "csv2json":
            records = read_csv(Path(args.src))
            write_json(Path(args.dst), records)
            print(f"{len(records)} records -> {args.dst}")

        elif args.command == "json2csv":
            records = read_json(Path(args.src))
            write_csv(Path(args.dst), records)
            print(f"{len(records)} records -> {args.dst}")

        elif args.command == "dedupe":
            lines = Path(args.path).read_text(encoding="utf-8").splitlines()
            kept = unique_lines(lines)
            print(f"{len(lines)} lines -> {len(kept)} unique")
            if args.out:
                Path(args.out).write_text("\n".join(kept) + "\n", encoding="utf-8")
                print(f"wrote {args.out}")
            else:
                for line in kept:
                    print(line)

    except FileNotFoundError as err:
        logger.error("missing file: %s", err.filename)
        return 1
    except ValueError as err:
        logger.error("%s", err)
        return 1

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
