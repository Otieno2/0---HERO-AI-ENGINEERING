"""charlm.py — a character n-gram language model, from counts."""
from __future__ import annotations

import collections
import math
import random

SENTENCES = [
    "The lighthouse stood at the end of the point and the keeper climbed its stair twice every night.",
    "He counted the steps because counting kept him awake and because the sea had no interest in him at all.",
    "On clear evenings the beam went out over the water and came back without news.",
    "On rough evenings the wind pressed against the glass and the lamp shook and he stood beside it with his hand on the rail.",
    "He kept a log in a book with a cracked spine and wrote the hour and the weather and the ships that passed.",
    "Some nights a fishing boat came close enough to shout and he shouted back and both of them laughed at nothing.",
    "In the morning he slept while the sun did the work of being seen.",
    "The relief boat came on the ninth day with bread and oil and a letter he did not open.",
    "He carried the oil up the stair one can at a time and set each can in the cold room below the lamp.",
    "The glass needed cleaning and the brass needed polishing and the wick needed trimming twice a week.",
    "In winter the point was cut off for a month and the keeper spoke to nobody but the gulls.",
    "The gulls were not good company but they were company and he fed them the ends of the bread.",
    "A ship went down in the bay in the year before he came and men still argued about the light.",
    "They said the light had been late and he said the light had been lit and neither of them had been there.",
    "He learned the sound of the swell on the rocks the way a man learns a language he will never speak.",
    "When the fog came the horn spoke for him and he sat below it and felt the noise in his teeth.",
    "The inspector came once a year and wrote in the book and drank the tea and went away again.",
    "He was not lonely in the way that people on the shore meant when they said the word.",
    "He was alone and the difference mattered to him even if it did not matter to them.",
    "At the end of the last winter he walked down the stair and did not look back at the tower.",
]

VOCAB = len(set(" ".join(SENTENCES)))


def build(lines: list[str], order: int) -> dict[str, collections.Counter]:
    counts: dict[str, collections.Counter] = collections.defaultdict(collections.Counter)
    for line in lines:
        padded = "^" * (order - 1) + line + "$" * (order - 1)
        for i in range(len(padded) - order):
            counts[padded[i:i + order]][padded[i + order]] += 1
    return counts


def perplexity(counts, lines, order: int, alpha: float = 1.0) -> float:
    total, n = 0.0, 0
    for line in lines:
        padded = "^" * (order - 1) + line + "$" * (order - 1)
        for i in range(len(padded) - order):
            context, nxt = padded[i:i + order], padded[i + order]
            seen = counts.get(context)
            prob = 1.0 / VOCAB if seen is None else \
                (seen[nxt] + alpha) / (sum(seen.values()) + alpha * VOCAB)
            total += -math.log(prob)
            n += 1
    return math.exp(total / n)


def sample(counts, order: int, seed: int, temperature: float = 1.0, n: int = 200) -> str:
    rng = random.Random(seed)
    starts = [c for c in counts if c.startswith("^" * (order - 1))]
    context = rng.choice(starts)
    out = [context.lstrip("^")]
    for _ in range(n):
        options = counts.get(context)
        if not options:
            context = rng.choice(starts)
            out.append(context.lstrip("^"))
            continue
        chars = list(options)
        weights = [v ** (1 / temperature) for v in options.values()]
        nxt = rng.choices(chars, weights=weights, k=1)[0]
        if nxt == "$":
            out.append(" ")
            context = rng.choice(starts)
            continue
        out.append(nxt)
        context = (context + nxt)[-order:]
    return "".join(out)


if __name__ == "__main__":
    split = int(len(SENTENCES) * 0.8)
    train, test = SENTENCES[:split], SENTENCES[split:]
    print("sentences", len(SENTENCES), "chars", len(" ".join(SENTENCES)), "vocab", VOCAB)
    print("train", len(train), "test", len(test))

    for order in (1, 2, 3, 4, 5):
        counts = build(train, order)
        print(f"order {order}: contexts {len(counts):>4}  perplexity {perplexity(counts, test, order):7.2f}")

    counts3 = build(train, 3)
    for temperature in (0.1, 0.5, 1.0, 1.5):
        print(f"\nT={temperature}: {sample(counts3, 3, seed=7, temperature=temperature)[:150]}")
