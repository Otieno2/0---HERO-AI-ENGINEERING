from __future__ import annotations

import json
from dataclasses import asdict, dataclass
from pathlib import Path
from typing import Iterable, Mapping


@dataclass(frozen=True)
class ModelPrice:
    input_usd_per_1k: float
    output_usd_per_1k: float


@dataclass(frozen=True)
class UsageSummary:
    requests: int
    input_tokens: int
    output_tokens: int
    total_cost_usd: float
    mean_latency_ms: float
    cost_by_model: dict[str, float]

    def to_dict(self) -> dict:
        return asdict(self)


def load_prices(path: str | Path) -> dict[str, ModelPrice]:
    data = json.loads(Path(path).read_text(encoding="utf-8"))
    prices: dict[str, ModelPrice] = {}
    for model, rates in data.items():
        price = ModelPrice(float(rates["input_usd_per_1k"]), float(rates["output_usd_per_1k"]))
        if price.input_usd_per_1k < 0 or price.output_usd_per_1k < 0:
            raise ValueError(f"prices for {model} must not be negative")
        prices[model] = price
    return prices


def summarise_usage(records: Iterable[Mapping], prices: Mapping[str, ModelPrice]) -> UsageSummary:
    count = input_total = output_total = latency_total = 0
    total_cost = 0.0
    by_model: dict[str, float] = {}
    for line_number, record in enumerate(records, start=1):
        try:
            model = str(record["model"])
            input_tokens = int(record["input_tokens"])
            output_tokens = int(record["output_tokens"])
            latency_ms = float(record["latency_ms"])
        except (KeyError, TypeError, ValueError) as exc:
            raise ValueError(f"usage record {line_number} is missing or has invalid fields") from exc
        if input_tokens < 0 or output_tokens < 0 or latency_ms < 0:
            raise ValueError(f"usage record {line_number} contains a negative metric")
        if model not in prices:
            raise ValueError(f"no pricing configured for model {model!r}")
        rate = prices[model]
        cost = (input_tokens / 1000 * rate.input_usd_per_1k
                + output_tokens / 1000 * rate.output_usd_per_1k)
        count += 1
        input_total += input_tokens
        output_total += output_tokens
        latency_total += latency_ms
        total_cost += cost
        by_model[model] = by_model.get(model, 0.0) + cost

    return UsageSummary(
        requests=count,
        input_tokens=input_total,
        output_tokens=output_total,
        total_cost_usd=round(total_cost, 8),
        mean_latency_ms=0.0 if not count else round(latency_total / count, 2),
        cost_by_model={name: round(value, 8) for name, value in sorted(by_model.items())},
    )


def read_jsonl(path: str | Path) -> list[dict]:
    records = []
    with Path(path).open(encoding="utf-8") as handle:
        for line_number, line in enumerate(handle, start=1):
            if not line.strip():
                continue
            try:
                records.append(json.loads(line))
            except json.JSONDecodeError as exc:
                raise ValueError(f"invalid JSON on line {line_number}") from exc
    return records
