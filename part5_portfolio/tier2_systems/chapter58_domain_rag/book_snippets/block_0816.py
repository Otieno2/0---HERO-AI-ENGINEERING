embedder = LocalEmbeddingClient("YOUR_INSTALLED_EMBEDDING_MODEL")

vectors = []
for start in range(0, len(passages), 32):
    batch = passages[start:start + 32]
    vectors.extend(embedder.embed([item.text for item in batch]))

store = ChromaPassageStore("shared_data/domain_rag_chroma")
store.upsert(passages, vectors)
