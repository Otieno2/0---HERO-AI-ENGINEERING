def ingest_file(path: str) -> int:
    pages = load_document(path)
    chunks = chunk_pages(pages, CHUNK_CHARS, CHUNK_OVERLAP)
    if not chunks:
        raise ValueError("No text chunks were created from this document.")

    vectors = embed_texts([chunk.text for chunk in chunks])
    if len(vectors) != len(chunks):
        raise RuntimeError("Embedding count does not match chunk count.")

    collection = get_collection()
    source_key = chunks[0].source_key
    existing = collection.get(
        where={"source_key": source_key},
        include=["metadatas"],
    )
    existing_ids = existing.get("ids", [])
    if existing_ids:
        collection.delete(ids=existing_ids)

    metadatas = []
    for chunk in chunks:
        metadatas.append(
            {
                "source": chunk.source,
                "source_key": chunk.source_key,
                "page": chunk.page if chunk.page is not None else 0,
                "chunk_index": chunk.chunk_index,
                "content_hash": chunk.content_hash,
                "embedding_model": EMBED_MODEL,
            }
        )

    collection.upsert(
        ids=[chunk.chunk_id for chunk in chunks],
        embeddings=vectors,
        documents=[chunk.text for chunk in chunks],
        metadatas=metadatas,
    )
    return len(chunks)
