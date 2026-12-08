import pytest
from rag_eval.core import evaluate_dataset, evaluate_query


def test_reciprocal_rank_is_one_based():
    result = evaluate_query(["doc-a", "doc-b", "doc-c"], {"doc-b"}, 3)
    assert result.reciprocal_rank == pytest.approx(0.5)


def test_precision_recall_and_hit_are_distinct():
    result = evaluate_query(["a", "x", "b"], {"a", "b", "c"}, 2)
    assert result.precision_at_k == 0.5
    assert result.recall_at_k == pytest.approx(1 / 3)
    assert result.hit_at_k == 1.0


def test_dataset_aggregates_query_metrics():
    dataset = {
        "q1": {"relevant": ["a"], "retrieved": ["a", "b"]},
        "q2": {"relevant": ["z"], "retrieved": ["x", "z"]},
    }
    result = evaluate_dataset(dataset, k=2)
    assert result.query_count == 2
    assert result.mean_reciprocal_rank == pytest.approx(0.75)


def test_empty_relevance_is_rejected():
    with pytest.raises(ValueError, match="at least one relevant"):
        evaluate_query(["a"], set(), 1)
