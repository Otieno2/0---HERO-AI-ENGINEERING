from __future__ import annotations

import argparse
import json

from .core import load_prices, read_jsonl, summarise_usage


def main() -> int:
    parser = argparse.ArgumentParser(description="Estimate token usage cost from local JSONL logs")
    parser.add_argument("usage_jsonl")
    parser.add_argument("--pricing", required=True)
    parser.add_argument("--budget-usd", type=float)
    args = parser.parse_args()
    summary = summarise_usage(read_jsonl(args.usage_jsonl), load_prices(args.pricing))
    output = summary.to_dict()
    if args.budget_usd is not None:
        output["budget_usd"] = args.budget_usd
        output["over_budget"] = summary.total_cost_usd > args.budget_usd
    print(json.dumps(output, indent=2))
    return 0 if args.budget_usd is None or summary.total_cost_usd <= args.budget_usd else 2


if __name__ == "__main__":
    raise SystemExit(main())
