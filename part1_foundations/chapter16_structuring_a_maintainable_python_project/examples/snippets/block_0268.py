"""Command-line interface: the only module that prints."""

import argparse
import logging

from . import __version__
from .config import log_level, notes_path
from .core import make_note, search, summarise
from .storage import load, save


def build_parser():
    parser = argparse.ArgumentParser(prog="notekit", description="Store and search notes.")
    parser.add_argument("--version", action="version", version=f"notekit {__version__}")
    sub = parser.add_subparsers(dest="command", required=True)

    p_add = sub.add_parser("add", help="add a note")
    p_add.add_argument("text", help="the note text")

    sub.add_parser("list", help="list all notes")

    p_search = sub.add_parser("search", help="search notes")
    p_search.add_argument("term", help="text to look for")

    sub.add_parser("stats", help="show note statistics")
    return parser


def main(argv=None):
    logging.basicConfig(level=log_level(),
                        format="%(levelname)s %(name)s: %(message)s")
    logger = logging.getLogger(__name__)

    args = build_parser().parse_args(argv)
    path = notes_path()
    logger.debug("using store at %s", path)

    try:
        if args.command == "add":
            notes = load(path)
            notes.append(make_note(args.text))
            save(path, notes)
            print(f"added note {len(notes)}: {notes[-1]['text']}")

        elif args.command == "list":
            notes = load(path)
            if not notes:
                print("no notes yet")
                return 0
            for i, note in enumerate(notes, start=1):
                print(f"{i}. {note['text']}")

        elif args.command == "search":
            hits = search(load(path), args.term)
            print(f"{len(hits)} match{'es' if len(hits) != 1 else ''}")
            for i, note in enumerate(hits, start=1):
                print(f"  {i}. {note['text']}")

        elif args.command == "stats":
            s = summarise(load(path))
            print(f"notes: {s['count']}  characters: {s['chars']}")

    except ValueError as err:
        logger.error("%s", err)
        return 1

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
