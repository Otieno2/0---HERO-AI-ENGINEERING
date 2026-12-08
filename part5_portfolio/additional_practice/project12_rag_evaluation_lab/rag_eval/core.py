from __future__ import annotations

from dataclasses import asdict, dataclass
from typing import Mapping, Sequence


@dataclass(frozen=True)
class QueryMetrics:
    precision_at_k: float
    recall_at_k: float
    hit_at_k: float
    reciprocal_rank: float


@dataclass(frozen=True)
class EvaluationSummary:
    k: int
    query_count: int
    mean_precision_at_k: float
    mean_recall_at_k: float
    hit_rate_at_k: float
    mean_reciprocal_rank: float

    def to_dict(self) -> dict:
        return asdict(self)


def evaluate_query(retrieved: Sequence[str], relevant: set[str], k: int) -> QueryMetrics:
    if k <= 0:
        raise ValueError("k must be positive")
    if not relevant:
        raise ValueError("each evaluated query must have at least one relevant document")
    top = list(retrieved[:k])
    relevant_count = sum(1 for item in top if item in relevant)
    first_relevant_rank = next((index + 1 for index, item in enumerate(retrieved) if item in relevant), None)
    return QueryMetrics(
        precision_at_k=relevant_count / k,
        recall_at_k=relevant_count / len(relevant),
        hit_at_k=1.0 if relevant_count else 0.0,
        reciprocal_rank=0.0 if first_relevant_rank is None else 1.0 / first_relevant_rank,
    )


def evaluate_dataset(dataset: Mapping[str, Mapping[str, Sequence[str]]], k: int = 5) -> EvaluationSummary:
    if not dataset:
        raise ValueError("evaluation dataset must contain at least one query")
    metrics = []
    for query_id, record in dataset.items():
        if "relevant" not in record or "retrieved" not in record:
            raise ValueError(f"query {query_id!r} needs relevant and retrieved lists")
        metrics.append(evaluate_query(record["retrieved"], set(record["relevant"]), k))
    count = len(metrics)
    return EvaluationSummary(
        k=k,
        query_count=count,
        mean_precision_at_k=sum(item.precision_at_k for item in metrics) / count,
        mean_recall_at_k=sum(item.recall_at_k for item in metrics) / count,
        hit_rate_at_k=sum(item.hit_at_k for item in metrics) / count,
        mean_reciprocal_rank=sum(item.reciprocal_rank for item in metrics) / count,
    )
