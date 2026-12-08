"""Optional adapter for a persistent Chroma collection."""
from __future__ import annotations


class ChromaPassageStore:
    def __init__(self, path: str, collection: str = "domain_passages"):
        try:
            import chromadb
        except ImportError as exc:
            raise RuntimeError("Install chromadb to use this optional adapter") from exc
        self.client = chromadb.PersistentClient(path=path)
        self.collection = self.client.get_or_create_collection(collection)

    def upsert(self, passages: list[dict], embeddings: list[list[float]]) -> None:
        if len(passages) != len(embeddings):
            raise ValueError("Each passage must have one embedding")
        self.collection.upsert(
            ids=[p["chunk_id"] for p in passages],
            documents=[p["quote"] for p in passages],
            embeddings=embeddings,
            metadatas=[{k: p[k] for k in ("source_id", "title", "domain", "trust_tier", "effective_date")} for p in passages],
        )
