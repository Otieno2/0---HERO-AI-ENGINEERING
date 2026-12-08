# embedkit/embedder.py
from __future__ import annotations

import json
from dataclasses import dataclass

import numpy as np


@dataclass
class Embedder:
    dim: int = 64
    window: int = 5
    words: list[str] | None = None
    matrix: np.ndarray | None = None

    def fit(self, texts: list[str]) -> "Embedder":
        self.words = sorted({w for t in texts for w in t.split()})
        index = {w: i for i, w in enumerate(self.words)}
        counts = np.zeros((len(self.words), len(self.words)))
        for text in texts:
            ids = [index[w] for w in text.split() if w in index]
            for i, wi in enumerate(ids):
                for j in range(max(0, i - self.window), min(len(ids), i + self.window + 1)):
                    if j != i:
                        counts[wi, ids[j]] += 1.0 / abs(j - i)
        total = counts.sum()
        row = counts.sum(axis=1, keepdims=True)
        col = counts.sum(axis=0, keepdims=True)
        with np.errstate(divide="ignore", invalid="ignore"):
            pmi = np.log((counts * total) / (row * col))
        ppmi = np.nan_to_num(np.maximum(pmi, 0.0))
        u, s, _ = np.linalg.svd(ppmi, full_matrices=False)
        self.matrix = u[:, :self.dim] * np.sqrt(s[:self.dim])
        return self

    def embed(self, text: str) -> np.ndarray:
        if self.matrix is None or self.words is None:
            raise RuntimeError("call fit() or load() before embed()")
        index = {w: i for i, w in enumerate(self.words)}
        vectors = [self.matrix[index[w]] for w in text.split() if w in index]
        if not vectors:
            return np.zeros(self.dim)            # out-of-vocabulary: an honest zero vector
        return np.mean(vectors, axis=0)

    def embed_batch(self, texts: list[str]) -> np.ndarray:
        return np.array([self.embed(t) for t in texts])

    def save(self, path: str) -> None:
        np.savez(path, matrix=self.matrix, words=np.array(self.words),
                 dim=self.dim, window=self.window)

    @classmethod
    def load(cls, path: str) -> "Embedder":
        data = np.load(path + ".npz" if not path.endswith(".npz") else path)
        return cls(dim=int(data["dim"]), window=int(data["window"]),
                   words=list(map(str, data["words"])), matrix=data["matrix"])
