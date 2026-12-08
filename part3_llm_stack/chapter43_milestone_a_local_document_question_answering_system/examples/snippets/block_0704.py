collection = client.get_or_create_collection(
    name="hero_documents",
    metadata={
        "hnsw:space": "cosine",
        "embedding_model": "embeddinggemma",
    },
    embedding_function=None,
)
