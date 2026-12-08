# searchkit/index.py
from __future__ import annotations

from dataclasses import dataclass


@dataclass
class Hit:
    doc_id: str
    score: float
    metadata: dict


class Index:
    '''One interface, three implementations, one scorecard.'''

    def add(self, ids: list[str], vectors, metadatas: list[dict] | None = None) -> None:
        raise NotImplementedError

    def search(self, vector, k: int = 10, where: dict | None = None) -> list[Hit]:
        raise NotImplementedError

    def delete(self, ids: list[str]) -> None:
        raise NotImplementedError

    def count(self) -> int:
        raise NotImplementedError

    def fingerprint(self) -> dict:
        '''Metric, dimension, model fingerprint, and parameters. Stored with every result.'''
        raise NotImplementedError
