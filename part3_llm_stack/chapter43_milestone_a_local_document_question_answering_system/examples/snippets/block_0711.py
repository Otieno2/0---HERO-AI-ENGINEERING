def retrieve(question: str, top_k: int = TOP_K) -> list[RetrievedPassage]:
    if not question.strip():
        raise ValueError("Question must not be empty.")
    if top_k < 1:
        raise ValueError("top_k must be positive.")

    collection = get_collection()
    count = collection.count()
    if count == 0:
        return []

    query_vector = embed_texts([question])[0]
    result = collection.query(
        query_embeddings=[query_vector],
        n_results=min(top_k, count),
        include=["documents", "metadatas", "distances"],
    )

    passages = []
    ids = result.get("ids", [[]])[0]
    documents = result.get("documents", [[]])[0]
    metadatas = result.get("metadatas", [[]])[0]
    distances = result.get("distances", [[]])[0]

    for chunk_id, document, metadata, distance in zip(
        ids, documents, metadatas, distances
    ):
        similarity = 1.0 - float(distance)
        page_number = int(metadata.get("page", 0))
        passages.append(
            RetrievedPassage(
                chunk_id=chunk_id,
                source=metadata.get("source", "unknown source"),
                page=page_number if page_number > 0 else None,
                chunk_index=int(metadata.get("chunk_index", 0)),
                text=document or "",
                distance=float(distance),
            )
        )

    return passages
