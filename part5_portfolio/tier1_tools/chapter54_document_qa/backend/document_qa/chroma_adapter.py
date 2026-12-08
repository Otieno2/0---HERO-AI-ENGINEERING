"""Optional Chroma persistence adapter; install `chromadb` to use it."""
from __future__ import annotations

from typing import Sequence


class ChromaPassageStore:
    def __init__(self, path: str, collection: str = "hero_documents"):
        try:
            import chromadb
        except ImportError as exc:
            raise RuntimeError("Install the optional dependency with: pip install chromadb") from exc
        self.client = chromadb.PersistentClient(path=path)
        self.collection = self.client.get_or_create_collection(collection)

    def upsert(self, ids: Sequence[str], texts: Sequence[str], embeddings: Sequence[list[float]],
               metadatas: Sequence[dict] | None = None) -> None:
        if not (len(ids) == len(texts) == len(embeddings)):
            raise ValueError("ids, texts and embeddings must have equal lengths")
        self.collection.upsert(ids=list(ids), documents=list(texts), embeddings=list(embeddings),
                               metadatas=list(metadatas) if metadatas else None)

    def query(self, embedding: list[float], limit: int = 5):
        return self.collection.query(query_embeddings=[embedding], n_results=limit)
