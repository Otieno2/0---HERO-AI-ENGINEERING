# Project 13 — AI Usage Cost Monitor

**Purpose:** aggregate token-usage JSONL records against a user-supplied pricing file and report total estimated cost and latency. No provider API is called.

## Run

```bash
python -m pytest -q
python -m usage_monitor.cli sample_data/usage.jsonl --pricing sample_data/pricing.example.json --budget-usd 0.10
```

Uses only the Python standard library. Currency in the example is USD. The rates are explicitly synthetic teaching values and are not current provider prices.

## Input format

Each JSONL line must contain `model`, `input_tokens`, `output_tokens` and `latency_ms`. The pricing JSON maps model names to `input_usd_per_1k` and `output_usd_per_1k`.

## Exercises

1. Add per-day aggregation from the `timestamp` field.
2. Add p50 and p95 latency calculations.
3. Reject unknown models with a useful message or allow a separately configured fallback rate.
4. Add a budget warning percentage (for example, warn at 80% of budget).

## Limits

The project does not read provider billing systems and cannot account for every provider-specific charge, caching discount, batch rate or non-token fee. Check the provider's own current price page before using any price in a real cost estimate.
