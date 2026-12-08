def main(argv=None):
    args = build_parser().parse_args(argv)
    logging.basicConfig(level=..., format=...)

    try:
        if args.command == "stats":
            ...
        elif args.command == "csv2json":
            ...
    except FileNotFoundError as err:
        logger.error("missing file: %s", err.filename)
        return 1
    except ValueError as err:
        logger.error("%s", err)
        return 1

    return 0
