import pytest
from usage_monitor.core import ModelPrice, read_jsonl, summarise_usage


def test_costs_tokens_and_latency_are_aggregated():
    prices = {"x": ModelPrice(0.001, 0.002)}
    records = [
        {"model": "x", "input_tokens": 1000, "output_tokens": 500, "latency_ms": 400},
        {"model": "x", "input_tokens": 500, "output_tokens": 500, "latency_ms": 600},
    ]
    result = summarise_usage(records, prices)
    assert result.requests == 2
    assert result.input_tokens == 1500
    assert result.output_tokens == 1000
    assert result.total_cost_usd == pytest.approx(0.0035)
    assert result.mean_latency_ms == 500


def test_unknown_model_fails_clearly():
    with pytest.raises(ValueError, match="no pricing configured"):
        summarise_usage([{"model": "unknown", "input_tokens": 1,
                          "output_tokens": 1, "latency_ms": 1}], {})


def test_negative_tokens_are_rejected():
    with pytest.raises(ValueError, match="negative"):
        summarise_usage([{"model": "x", "input_tokens": -1,
                          "output_tokens": 1, "latency_ms": 1}], {"x": ModelPrice(1, 1)})
