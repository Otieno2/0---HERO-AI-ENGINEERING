from collections.abc import Sequence


def recall_at_k(
    retrieved_ids: Sequence[str],
    relevant_ids: set[str],
    k: int,
) -> float:
    if k < 1:
        raise ValueError("k must be at least 1")
    if not relevant_ids:
        raise ValueError("relevant_ids must not be empty")

    top_k = set(retrieved_ids[:k])
    return len(top_k & relevant_ids) / len(relevant_ids)


def reciprocal_rank(
    retrieved_ids: Sequence[str],
    relevant_ids: set[str],
) -> float:
    if not relevant_ids:
        raise ValueError("relevant_ids must not be empty")

    for rank, document_id in enumerate(retrieved_ids, start=1):
        if document_id in relevant_ids:
            return 1.0 / rank
    return 0.0


def mean_reciprocal_rank(
    query_results: Sequence[tuple[Sequence[str], set[str]]],
) -> float:
    if not query_results:
        raise ValueError("query_results must not be empty")

    scores = [
        reciprocal_rank(retrieved_ids, relevant_ids)
        for retrieved_ids, relevant_ids in query_results
    ]
    return sum(scores) / len(scores)
