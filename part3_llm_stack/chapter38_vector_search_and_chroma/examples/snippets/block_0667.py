'''chroma_lab.py - the same questions, asked of a vector database.

pip install numpy chromadb
'''
from __future__ import annotations

import time

import chromadb
import numpy as np
from chromadb.config import Settings


def unit(X):
    return X / (np.linalg.norm(X, axis=1, keepdims=True) + 1e-12)


def mixture(n, d=64, clusters=500, seed=1, noise=0.35):
    r = np.random.default_rng(seed)
    centers = r.standard_normal((clusters, d)).astype(np.float32)
    idx = r.integers(0, clusters, n)
    return unit(centers[idx] + noise * r.standard_normal((n, d)).astype(np.float32))


client = chromadb.EphemeralClient(settings=Settings(anonymized_telemetry=False))

N = 240
DOCS = unit(np.random.default_rng(0).standard_normal((N, 64)).astype(np.float32))
urgent = np.random.default_rng(0).random(N) < 0.03
QUERIES = unit(DOCS[np.random.default_rng(0).choice(N, 50, replace=False)]
               + 0.25 * np.random.default_rng(0).standard_normal((50, 64)).astype(np.float32))

small = client.get_or_create_collection("docs", metadata={"hnsw:space": "cosine"})
small.add(ids=[f"d{i}" for i in range(N)],
          embeddings=[list(map(float, v)) for v in DOCS],
          metadatas=[{"urgent": bool(urgent[i])} for i in range(N)],
          documents=[f"document {i}" for i in range(N)])

q = [float(x) for x in QUERIES[0]]
result = small.query(query_embeddings=[q], n_results=10)
flat = [f"d{i}" for i in np.argsort(-(DOCS @ QUERIES[0]))[:10]]
hit = int(result["ids"][0][0][1:])
print(f"agreement with a numpy flat scan on {N} documents: "
      f"{len(set(result['ids'][0]) & set(flat))}/10 of the top 10")
print(f"top distance {result['distances'][0][0]:.4f} | 1 - cosine "
      f"{1 - float(DOCS[hit] @ QUERIES[0]):.4f}")

times = []
for query in QUERIES[:20]:
    start = time.perf_counter()
    small.query(query_embeddings=[[float(x) for x in query]], n_results=10)
    times.append(time.perf_counter() - start)
print(f"query latency over {N} documents: median {np.median(times) * 1000:.2f} ms")
print(f"where={{'urgent': True}} returned "
      f"{len(small.query(query_embeddings=[q], n_results=10, where={'urgent': True})['ids'][0])} results")


def bench(name, data, metadata, queries):
    collection = client.get_or_create_collection(name, metadata=metadata)
    start = time.perf_counter()
    collection.add(ids=[f"x{i}" for i in range(len(data))],
                   embeddings=[list(map(float, v)) for v in data])
    build = time.perf_counter() - start
    recall, times = 0.0, []
    for query in queries:
        start = time.perf_counter()
        got = collection.query(query_embeddings=[[float(v) for v in query]], n_results=10)
        times.append(time.perf_counter() - start)
        truth = set(np.argsort(-(data @ query))[:10].tolist())
        recall += len(set(int(i[1:]) for i in got["ids"][0]) & truth) / 10
    return build, float(np.median(times)) * 1000, recall / len(queries)


BIG = mixture(5000, seed=1)
ISO = unit(np.random.default_rng(5).standard_normal((5000, 64)).astype(np.float32))
QB = mixture(30, seed=99)
print(f"\n{'index':<26}{'build':>7}{'ms/query':>10}{'recall@10':>11}")
for label, data, meta in (("clustered, default", BIG, {"hnsw:space": "cosine"}),
                          ("clustered, search_ef=200", BIG,
                           {"hnsw:space": "cosine", "hnsw:search_ef": 200}),
                          ("isotropic, default", ISO, {"hnsw:space": "cosine"})):
    build, ms, recall = bench(label.replace(" ", "-").replace(",", "").replace("=", ""), data, meta, QB)
    print(f"{label:<26}{build:>6.1f}s{ms:>10.2f}{recall:>11.3f}")
flat_times = []
for query in QB:
    start = time.perf_counter()
    np.argsort(-(BIG @ query))[:10]
    flat_times.append(time.perf_counter() - start)
print(f"{'numpy flat, same 5,000':<26}{'-':>7}{np.median(flat_times) * 1000:>10.3f}{1.0:>11.3f}")
