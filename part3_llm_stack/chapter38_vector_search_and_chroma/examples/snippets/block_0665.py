'''search_lab.py - exact search, IVF, product quantisation, filtering and hybrid ranking.'''
from __future__ import annotations

import collections
import math
import random
import time

import numpy as np

RNG = np.random.default_rng(0)


def mixture(n, d=64, clusters=500, seed=1, noise=0.35):
    '''Gaussian blobs on the unit sphere: a stand-in for embeddings, with structure.'''
    r = np.random.default_rng(seed)
    centers = r.standard_normal((clusters, d)).astype(np.float32)
    idx = r.integers(0, clusters, n)
    X = centers[idx] + noise * r.standard_normal((n, d)).astype(np.float32)
    return X / np.linalg.norm(X, axis=1, keepdims=True)


def unit(X):
    return X / (np.linalg.norm(X, axis=1, keepdims=True) + 1e-12)


def top10(scores):
    return np.argpartition(-scores, 10)[:10]


print("-- metric: the identity, then the ranking --")
X = unit(np.random.default_rng(1).standard_normal((2000, 64)).astype(np.float32))
Q = unit(np.random.default_rng(2).standard_normal((20, 64)).astype(np.float32))
worst = 0.0
for q in Q:
    worst = max(worst, float(np.abs((2 - 2 * (X @ q)) - ((X - q) ** 2).sum(axis=1)).max()))
print(f"  max |(2 - 2cos) - squaredL2| over 40,000 pairs: {worst:.2e}")
same = sum(np.array_equal(np.sort(top10(X @ q)), np.sort(np.argsort(((X - q) ** 2).sum(1))[:10]))
           for q in Q)
print(f"  cosine vs squared-L2: identical top-10 for {same}/{len(Q)} queries")

print("\n-- the normalisation trap: dot product ranks length as well as meaning --")
r = np.random.default_rng(3)
V = unit(r.standard_normal((400, 64)).astype(np.float32))
lengths = r.integers(20, 400, 600)
docs = np.zeros((600, 64), dtype=np.float32)
for i, n in enumerate(lengths):
    docs[i] = V[r.integers(0, len(V), n)].sum(axis=0)
dq_unit = unit(V[r.integers(0, len(V), 1)])[0]
dq = dq_unit * 40
by_dot = np.argsort(-(docs @ dq))[:10]
by_cos = np.argsort(-(unit(docs) @ dq_unit))[:10]
print(f"  sum-pooled vectors: mean length of top-10 by dot product {lengths[by_dot].mean():.0f} words")
print(f"                      mean length of top-10 by cosine      {lengths[by_cos].mean():.0f} words")
print(f"  overlap between the two top-10 sets: {len(set(by_dot) & set(by_cos))}/10")

print("\n-- exact search: latency against index size (64-d, single core) --")
for n in (1000, 10000, 50000):
    data = unit(mixture(n, seed=5))
    queries = unit(mixture(20, seed=6))
    times = []
    for q in queries:
        start = time.perf_counter()
        top10(data @ q)
        times.append(time.perf_counter() - start)
    median = float(np.median(times)) * 1000
    print(f"  N={n:>6}: {median:6.2f} ms/query  ({1000 / median:8.0f} queries/s)")


def chunked_assign(X, centers, block=2000):
    out = np.empty(len(X), dtype=np.int32)
    for i in range(0, len(X), block):
        out[i:i + block] = np.argmin(((X[i:i + block, None, :] - centers[None]) ** 2).sum(-1), axis=1)
    return out


def kmeans(X, k, iters=15, seed=0):
    r = np.random.default_rng(seed)
    centers = X[r.choice(len(X), k, replace=False)].copy()
    for _ in range(iters):
        assignment = chunked_assign(X, centers)
        for j in range(k):
            mask = assignment == j
            if mask.any():
                centers[j] = X[mask].mean(axis=0)
    return centers, chunked_assign(X, centers)


X = unit(mixture(20000, seed=1))
Q = unit(mixture(200, seed=7))
TRUTH = [set(top10(X @ q).tolist()) for q in Q]
start = time.perf_counter()
CENTERS, ASSIGN = kmeans(X, 100, iters=15, seed=3)
print(f"\n-- IVF: k-means with 100 lists over 20,000 vectors in {time.perf_counter() - start:.1f}s --")
LISTS = [np.where(ASSIGN == j)[0] for j in range(100)]
print(f"  list sizes: min {min(len(l) for l in LISTS)}, max {max(len(l) for l in LISTS)}")
print(f"  {'nprobe':>7}{'recall@10':>11}{'ms/query':>10}{'scanned':>9}")
for nprobe in (1, 2, 4, 8, 16, 32, 100):
    recall, times, scanned = 0.0, [], 0
    for q, truth in zip(Q, TRUTH):
        probe = np.argsort(((CENTERS - q) ** 2).sum(axis=1))[:nprobe]
        candidates = np.concatenate([LISTS[p] for p in probe])
        scanned = len(candidates)
        start = time.perf_counter()
        found = set(candidates[top10(X[candidates] @ q)].tolist())
        times.append(time.perf_counter() - start)
        recall += len(found & truth) / 10
    print(f"  {nprobe:>7}{recall / len(Q):>11.3f}{np.median(times) * 1000:>10.2f}{scanned:>9}")


def pq_bench(m, k, rerank=100, seed=11):
    sub = X.shape[1] // m
    train = X[RNG.choice(len(X), 5000, replace=False)]
    books, codes = [], np.zeros((len(X), m), dtype=np.int32)
    for j in range(m):
        centers, _ = kmeans(train[:, j * sub:(j + 1) * sub], k, iters=12, seed=seed + j)
        books.append(centers)
        seg = X[:, j * sub:(j + 1) * sub]
        codes[:, j] = np.argmin(((seg[:, None, :] - centers[None]) ** 2).sum(-1), axis=1)
    adc, reranked, times = 0.0, 0.0, []
    for q, want in zip(Q, TRUTH):
        table = np.stack([((c - q[j * sub:(j + 1) * sub]) ** 2).sum(axis=1)
                          for j, c in enumerate(books)])
        approx = -sum(table[j][codes[:, j]] for j in range(m))
        start = time.perf_counter()
        found = set(top10(approx).tolist())
        times.append(time.perf_counter() - start)
        adc += len(found & want) / 10
        candidates = np.argpartition(-approx, rerank)[:rerank]
        reranked += len(set(candidates[np.argsort(-(X[candidates] @ q))[:10]].tolist()) & want) / 10
    return adc / len(Q), reranked / len(Q), float(np.median(times)) * 1000


print("\n-- product quantisation: quality against the bit budget --")
print(f"  {'M x K':>9}{'bytes':>7}{'ADC recall':>12}{'rerank@100':>12}{'ms':>7}")
for m, k in ((8, 16), (8, 256), (16, 256)):
    adc, rr, ms = pq_bench(m, k)
    print(f"  {f'{m}x{k}':>9}{m * int(math.log2(k)) // 8:>7}{adc:>12.3f}{rr:>12.3f}{ms:>7.2f}")

N = 240
urgent = RNG.random(N) < 0.03
DOCS = unit(RNG.standard_normal((N, 64)).astype(np.float32))
QUERIES = unit(DOCS[RNG.choice(N, 50, replace=False)] + 0.25 * RNG.standard_normal((50, 64)).astype(np.float32))
print(f"\n-- metadata filter: {int(urgent.sum())} of {N} documents match 'urgent' --")
post_sizes, pre_sizes, post_hits, pre_hits = [], [], 0, 0
for q in QUERIES:
    order = np.argsort(-(DOCS @ q))
    post = [i for i in order[:10] if urgent[i]]
    flagged = np.where(urgent)[0]
    pre = flagged[np.argsort(-(DOCS[flagged] @ q))]
    post_sizes.append(len(post))
    pre_sizes.append(len(pre))
    post_hits += pre[0] in post
    pre_hits += pre[0] in pre[:10]
print(f"  post-filter: search 10, then keep matches -> mean {np.mean(post_sizes):.2f} results, "
      f"{sum(s == 0 for s in post_sizes)}/50 empty, best match found {post_hits}/50")
print(f"  pre-filter : search only matching docs    -> mean {np.mean(pre_sizes):.1f} results, "
      f"{sum(s == 0 for s in pre_sizes)}/50 empty, best match found {pre_hits}/50")

TOPICS = {"lighthouse": "keeper lamp stair wick oil beam fog horn gallery lens",
          "papers": "invoice receipt ledger credit debit balance statement audit entry total"}
rng = random.Random(0)
docs, tokens = [], []
for i in range(120):
    topic = "lighthouse" if i % 2 == 0 else "papers"
    toks = [rng.choice(TOPICS[topic].split()) for _ in range(9)]
    if i % 3 == 0:
        toks.append(f"code{i:03d}")
    docs.append(" ".join(toks))
    tokens.append(toks)

vocab = sorted({w for t in tokens for w in t})
index = {w: i for i, w in enumerate(vocab)}
DF = collections.Counter()
for t in tokens:
    DF.update(set(t))


def bow(text, ignore_codes=True):
    v = np.zeros(len(vocab))
    for w in text.split():
        if ignore_codes and w.startswith("code"):
            continue
        if w in index:
            v[index[w]] += 1
    return unit(v[None, :])[0]


def keyword(text):
    scores = np.zeros(len(docs))
    for w in text.split():
        if w in index:
            idf = math.log((len(docs) + 1) / (DF[w] + 1)) + 1
            for i, t in enumerate(tokens):
                if w in t:
                    scores[i] += idf
    return scores


code_docs = [i for i, t in enumerate(tokens) if any(w.startswith("code") for w in t)]
print(f"\n-- hybrid: {len(code_docs)} documents carry an exact code, queries give the code plus context --")
DOC_BOW = np.array([bow(d) for d in docs])
v_hits = k_hits = f_hits = 0
for i in code_docs[:12]:
    code = [w for w in tokens[i] if w.startswith("code")][0]
    query = code + " " + " ".join([w for w in tokens[i] if not w.startswith("code")][:3])
    vec_rank = np.argsort(-(DOC_BOW @ bow(query)))
    kw_rank = np.argsort(-keyword(query))
    fused = np.zeros(len(docs))
    for rank, doc in enumerate(vec_rank[:50]):
        fused[doc] += 1.0 / (60 + rank + 1)
    for rank, doc in enumerate(kw_rank[:50]):
        fused[doc] += 1.0 / (60 + rank + 1)
    v_hits += vec_rank[0] == i
    k_hits += kw_rank[0] == i
    f_hits += int(np.argmax(fused)) == i
print(f"  vector only (the code token is invisible to the embedding): top-1 correct {v_hits}/12")
print(f"  keyword only (IDF notices the rare token):                 top-1 correct {k_hits}/12")
print(f"  RRF fusion of the two ranked lists:                        top-1 correct {f_hits}/12")

print("\n-- chunking: how much of a document's vector survives in a half --")
full_sims, cross_sims = [], []
for i in range(60):
    topic = rng.choice(list(TOPICS))
    words = [rng.choice(TOPICS[topic].split()) for _ in range(40)]
    whole = bow(" ".join(words))
    a = bow(" ".join(words[:20]))
    b = bow(" ".join(words[20:]))
    full_sims.append(max(whole @ a, whole @ b))
    cross_sims.append(a @ b)
print(f"  mean cosine(full document, its better half): {np.mean(full_sims):.3f}")
print(f"  mean cosine(first half, second half):        {np.mean(cross_sims):.3f}")
