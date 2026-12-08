import chromadb
from chromadb.config import Settings

client = chromadb.EphemeralClient(settings=Settings(anonymized_telemetry=False))
collection = client.get_or_create_collection("docs", metadata={"hnsw:space": "cosine"})

collection.add(
    ids=["d0", "d1"],
    embeddings=[[0.1, 0.2, 0.3], [0.9, 0.0, 0.1]],
    metadatas=[{"tenant": 42, "lang": "en"}, {"tenant": 7, "lang": "fr"}],
    documents=["the keeper climbed the stair", "invoice total 1204.75"],
)

results = collection.query(
    query_embeddings=[[0.1, 0.2, 0.31]],
    n_results=10,
    where={"tenant": 42},          # applied natively, not after the search
)
print(results["ids"][0], results["distances"][0], results["documents"][0])
