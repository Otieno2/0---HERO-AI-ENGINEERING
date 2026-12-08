import argparse

def build_parser():
    parser = argparse.ArgumentParser(prog="notekit", description="Store and search notes.")
    sub = parser.add_subparsers(dest="command", required=True)

    p_add = sub.add_parser("add", help="add a note")
    p_add.add_argument("text")

    p_list = sub.add_parser("list", help="list all notes")

    p_search = sub.add_parser("search", help="search notes")
    p_search.add_argument("term")

    return parser

def main(argv=None):
    args = build_parser().parse_args(argv)
    ...
