# llmclient/retry.py
from __future__ import annotations

import random

RETRYABLE = {408, 409, 425, 429, 500, 502, 503, 504}
FATAL = {400, 401, 403, 404, 413, 422}


def classify(status: int) -> str:
    '''Unknown codes are fatal, never retryable: the safe default.'''
    if status in RETRYABLE:
        return "retry"
    return "fatal"


def delay(attempt: int, retry_after: str | None, *, base: float = 0.5,
          cap: float = 8.0, jitter: bool = True) -> float:
    if retry_after is not None:
        return float(retry_after)                      # the server knows better
    wait = min(cap, base * 2 ** (attempt - 1))
    if jitter:
        wait *= random.uniform(0.5, 1.0)
    return wait
