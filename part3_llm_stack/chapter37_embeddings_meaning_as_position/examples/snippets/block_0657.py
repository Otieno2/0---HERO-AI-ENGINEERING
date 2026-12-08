'''embed_lab.py - embeddings from counts, measured on a corpus you generate yourself.

pip install numpy
'''
from __future__ import annotations

import collections
import math
import random

import numpy as np

TOPICS = {
    "lighthouse": "keeper lamp stair wick oil beam fog horn gallery lens",
    "knots":      "rope hitch bend loop splice line fray moor cleat whipping",
    "tides":      "tide moon slack ebb flood current chart spring neap datum",
    "birds":      "gull tern plumage migration nest beak colony cliff wing",
    "weather":    "squall barometer front cloud wind gust rain pressure storm forecast",
    "papers":     "invoice receipt ledger credit debit balance statement audit entry total",
}
VOCAB = {topic: words.split() for topic, words in TOPICS.items()}
FUNCTION = "inspect clean record repair report".split()
FILLER = "the a and of on in to with for at it was is".split()


def make_docs(seed, per_topic=40, blend_p=0.4):
    '''A synthetic corpus with six topics and, deliberately, 40% cross-topic blends.'''
    rng = random.Random(seed)
    docs = []
    for topic, words in VOCAB.items():
        for _ in range(per_topic):
            if rng.random() < blend_p:
                other = rng.choice([t for t in VOCAB if t != topic])
                tokens = ([rng.choice(words) for _ in range(5)] + [rng.choice(FUNCTION)]
                          + [rng.choice(VOCAB[other]) for _ in range(4)])
                secondary = other
            else:
                tokens = [rng.choice(words) for _ in range(9)]
                secondary = None
            spaced = []
            for i, token in enumerate(tokens):
                spaced.append(token)
                if i < len(tokens) - 1 and rng.random() < 0.6:
                    spaced.append(rng.choice(FILLER))
            docs.append({"topic": topic, "secondary": secondary, "text": " ".join(spaced)})
    rng.shuffle(docs)
    return docs


DOCS = make_docs(seed=0, per_topic=40, blend_p=0.4)
WORDS = sorted({w for d in DOCS for w in d["text"].split()})
W2I = {w: i for i, w in enumerate(WORDS)}


# ---------------------------------------------------------------- counts
def cooccurrence(docs, window=5):
    '''Weighted by 1/distance: a neighbour two words away counts half as much as adjacent.'''
    matrix = np.zeros((len(WORDS), len(WORDS)))
    for doc in docs:
        ids = [W2I[w] for w in doc["text"].split()]
        for i, wi in enumerate(ids):
            lo, hi = max(0, i - window), min(len(ids), i + window + 1)
            for j in range(lo, hi):
                if j != i:
                    matrix[wi, ids[j]] += 1.0 / abs(j - i)
    return matrix


def ppmi(matrix):
    '''Positive pointwise mutual information: how much more often than chance two words meet.'''
    total = matrix.sum()
    row = matrix.sum(axis=1, keepdims=True)
    col = matrix.sum(axis=0, keepdims=True)
    with np.errstate(divide="ignore", invalid="ignore"):
        pmi = np.log((matrix * total) / (row * col))
    return np.nan_to_num(np.maximum(pmi, 0.0))


COUNTS = cooccurrence(DOCS, window=5)
MATRIX = ppmi(COUNTS)
U, S, VT = np.linalg.svd(MATRIX, full_matrices=False)
EXPLAINED = (S ** 2) / (S ** 2).sum()


def word_matrix(dim):
    '''The embedding: the first `dim` components, rescaled so true variance is preserved.'''
    return U[:, :dim] * np.sqrt(S[:dim])


def embed(text, dim=64):
    vectors = [word_matrix(dim)[W2I[w]] for w in text.split() if w in W2I]
    return np.mean(vectors, axis=0) if vectors else np.zeros(dim)


def cosine(a, b):
    na, nb = np.linalg.norm(a), np.linalg.norm(b)
    return float(a @ b / (na * nb)) if na and nb else 0.0


WORD_TOPIC = {w: t for t, ws in VOCAB.items() for w in ws}
WORD_TOPIC.update({w: "function" for w in FUNCTION})


# ---------------------------------------------------------------- evaluation
def rank(query, matrix):
    norms = np.linalg.norm(matrix, axis=1) * np.linalg.norm(query) + 1e-12
    return np.argsort(-(matrix @ query / norms))


def evaluate(queries, matrix, labels):
    top1, mrr = 0, 0.0
    for query, q in zip(queries, QUERIES):
        order = rank(query, matrix)
        top1 += labels[order[0]] == q["topic"]
        for position, index in enumerate(order[:10]):
            if labels[index] == q["topic"]:
                mrr += 1.0 / (position + 1)
                break
    return top1 / len(queries), mrr / len(queries)


QUERIES = make_docs(seed=99, per_topic=6, blend_p=0.4)[:30]
LABELS = [d["topic"] for d in DOCS]


def tfidf(docs):
    vocab = sorted({w for d in docs for w in d["text"].split()})
    index = {w: i for i, w in enumerate(vocab)}
    freq = collections.Counter()
    for d in docs:
        freq.update(set(d["text"].split()))
    m = np.zeros((len(docs), len(vocab)))
    for row, d in enumerate(docs):
        tokens = d["text"].split()
        counts = collections.Counter(tokens)
        for w, c in counts.items():
            m[row, index[w]] = (c / len(tokens)) * math.log((len(docs) + 1) / (freq[w] + 1))
    return m, index


TFIDF, TFIDX = tfidf(DOCS)


def tfidf_query(text):
    v = np.zeros(TFIDF.shape[1])
    tokens = text.split()
    for w in tokens:
        if w in TFIDX:
            v[TFIDX[w]] += 1.0 / len(tokens)
    return v


if __name__ == "__main__":
    print(f"docs {len(DOCS)} | vocabulary {len(WORDS)} | "
          f"blended docs {sum(1 for d in DOCS if d['secondary'])}")
    print(f"co-occurrence nonzeros {100 * (COUNTS > 0).mean():.1f}% | "
          f"PPMI zero fraction {100 * (MATRIX == 0).mean():.1f}%")
    print(f"top-6 components explain {100 * EXPLAINED[:6].sum():.1f}% of variance")

    m64 = word_matrix(64)
    precision = []
    for w in [w for w in WORDS if WORD_TOPIC.get(w) not in (None, "function")]:
        sims = sorted(((cosine(m64[W2I[w]], m64[W2I[x]]), x) for x in WORDS if x != w),
                      reverse=True)[:5]
        precision.append(sum(WORD_TOPIC.get(x) == WORD_TOPIC[w] for _, x in sims) / 5)
    print(f"word neighbour precision@5 (same topic): {np.mean(precision):.3f} "
          f"over {len(precision)} words\n")

    for target in ("lamp", "rope", "invoice"):
        sims = sorted(((cosine(m64[W2I[target]], m64[W2I[x]]), x)
                       for x in WORDS if x != target), reverse=True)[:5]
        print(f"  nearest to {target!r}: " + ", ".join(f"{x} {s:+.2f}" for s, x in sims))

    print("\nretrieval, blended corpus (30 queries, 240 docs) -- top-1 / MRR@10")
    for dim in (4, 8, 16, 32, 64, 128):
        docs = np.array([embed(d["text"], dim) for d in DOCS])
        queries = [embed(q["text"], dim) for q in QUERIES]
        top1, mrr = evaluate(queries, docs, LABELS)
        print(f"  SVD dim {dim:>3}: {top1:.3f} / {mrr:.3f}")
    docs = np.array([embed(d["text"], 8) for d in DOCS])
    top1, mrr = evaluate([tfidf_query(q["text"]) for q in QUERIES], TFIDF, LABELS)
    print(f"  TF-IDF      : {top1:.3f} / {mrr:.3f}")

    print("\ncosine between sentences that mean different things")
    for a, b in [("the keeper is safe to relight the lamp",
                  "the keeper is not safe to relight the lamp"),
                 ("the keeper cleans the lamp", "the lamp cleans the keeper"),
                 ("rope bends under load", "load bends under rope")]:
        print(f"  {cosine(embed(a), embed(b)):.3f}   {a!r} / {b!r}")

    vectors = np.array([embed(d["text"]) for d in DOCS])
    unit = vectors / np.linalg.norm(vectors, axis=1, keepdims=True)
    similarity = unit @ unit.T
    top1_counts = collections.Counter(int(i) for i in
                                      np.argmax(similarity - np.eye(len(DOCS)), axis=1))
    busiest = max(top1_counts.values())
    print(f"\nhubness: {len(top1_counts)} distinct top-1 targets; busiest is top-1 for "
          f"{busiest} docs ({100 * busiest / len(DOCS):.1f}%); "
          f"{len(DOCS) - len(top1_counts)} docs are never anyone's top-1")
    pairs = similarity[np.triu_indices(len(DOCS), k=1)]
    print(f"pairwise cosine: mean {pairs.mean():.3f} | p5 {np.percentile(pairs, 5):.3f} | "
          f"p50 {np.percentile(pairs, 50):.3f} | p95 {np.percentile(pairs, 95):.3f}")
    print(f"pairs above 0.80: {100 * (pairs > 0.80).mean():.2f}% | "
          f"below 0.30: {100 * (pairs < 0.30).mean():.2f}%")
