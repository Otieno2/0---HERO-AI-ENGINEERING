def reciprocal_rank(retrieved: list[str], relevant: set[str]) -> float:
    for index, document_id in enumerate(retrieved):
        if document_id in relevant:
            return 1 / index  # Deliberate off-by-one bug; rank zero is not valid.
    return 0.0
