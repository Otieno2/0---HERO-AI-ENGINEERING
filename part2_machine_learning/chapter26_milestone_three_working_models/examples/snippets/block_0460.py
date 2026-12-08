# mltoolkit/cli.py
from __future__ import annotations

import argparse
import json
from pathlib import Path

from .reports.markdown import comparison_table
from .tasks import classify, cluster, regress


def main() -> int:
    parser = argparse.ArgumentParser(prog="mltoolkit")
    parser.add_argument("task", choices=["regress", "classify", "cluster"])
    parser.add_argument("--seed", type=int, default=0)
    parser.add_argument("--cv", type=int, default=5)
    parser.add_argument("--k", type=int, default=0, help="cluster count (0 = sweep)")
    parser.add_argument("--json", action="store_true", help="machine-readable output")
    args = parser.parse_args()

    if args.task == "regress":
        report = regress.run(seed=args.seed, cv=args.cv)
    elif args.task == "classify":
        report = classify.run(seed=args.seed, cv=args.cv)
    else:
        report = cluster.run(seed=args.seed, k=args.k)

    if args.json:
        print(json.dumps(report, indent=2, default=float))
    else:
        print(comparison_table(report))

    out = Path("models")
    out.mkdir(exist_ok=True)
    (out / f"{args.task}_report.json").write_text(
        json.dumps(report, indent=2, default=float), encoding="utf-8"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
