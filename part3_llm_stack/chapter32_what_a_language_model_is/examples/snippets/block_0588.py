# ngramlab/model.py
from __future__ import annotations

import collections
import math


class NGramModel:
    def __init__(self, order: int = 3, alpha: float = 1.0) -> None:
        if order < 1:
            raise ValueError("order must be >= 1")
        self.order = order
        self.alpha = alpha
        self.counts: dict[str, collections.Counter] = collections.defaultdict(collections.Counter)
        self.vocab: set[str] = set()

    def fit(self, lines: list[str]) -> "NGramModel":
        self.counts = collections.defaultdict(collections.Counter)
        self.vocab = set("".join(lines))
        for line in lines:
            padded = "^" * (self.order - 1) + line + "$" * (self.order - 1)
            for i in range(len(padded) - self.order):
                self.counts[padded[i:self.order + i]][padded[i + self.order]] += 1
        return self

    def logprob(self, lines: list[str]) -> float:
        """Total log-probability of the given lines, under this model."""
        total = 0.0
        for line in lines:
            padded = "^" * (self.order - 1) + line + "$" * (self.order - 1)
            for i in range(len(padded) - self.order):
                context, nxt = padded[i:self.order + i], padded[i + self.order]
                seen = self.counts.get(context)
                if seen is None:
                    total += -math.log(1.0 / len(self.vocab))
                else:
                    total += -math.log((seen[nxt] + self.alpha) /
                                       (sum(seen.values()) + self.alpha * len(self.vocab)))
        return -total          # negative log-likelihood, the thing we minimise

    def perplexity(self, lines: list[str]) -> float:
        if not self.vocab:
            raise ValueError("call fit() before perplexity()")
        n = sum(len(line) + (self.order - 1) for line in lines)   # chars + end markers scored
        return math.exp(self.logprob(lines) / n)
