'''tokenlab.py — a character-level BPE tokenizer, small enough to inspect.'''
from __future__ import annotations

import collections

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


def train_bpe(text: str, num_merges: int) -> list[tuple[str, str]]:
    '''Learn an ordered list of merges. The list is the tokenizer.'''
    symbols = list(text)
    merges: list[tuple[str, str]] = []
    for _ in range(num_merges):
        pairs = collections.Counter(zip(symbols, symbols[1:]))
        if not pairs:
            break
        (a, b), count = pairs.most_common(1)[0]
        if count < 2:                      # a pair seen once is not a pattern
            break
        merges.append((a, b))
        merged, i = [], 0
        while i < len(symbols):
            if i < len(symbols) - 1 and symbols[i] == a and symbols[i + 1] == b:
                merged.append(a + b)
                i += 2
            else:
                merged.append(symbols[i])
                i += 1
        symbols = merged
    return merges


def encode(text: str, merges: list[tuple[str, str]]) -> list[str]:
    '''Replay the merges in the order they were learned.'''
    symbols = list(text)
    for a, b in merges:
        merged, i = [], 0
        while i < len(symbols):
            if i < len(symbols) - 1 and symbols[i] == a and symbols[i + 1] == b:
                merged.append(a + b)
                i += 2
            else:
                merged.append(symbols[i])
                i += 1
        symbols = merged
    return symbols


def decode(tokens: list[str]) -> str:
    return "".join(tokens)


if __name__ == "__main__":
    corpus = " ".join(SENTENCES)
    print("corpus:", len(corpus), "chars,", len(set(corpus)), "distinct symbols")

    trained = {n: train_bpe(corpus, n) for n in (50, 150, 400)}
    print("merges actually learned:", {n: len(m) for n, m in trained.items()})
    print("first 15 merges:", trained[150][:15])

    samples = {
        "English prose": "The keeper climbed the stair because the lamp had gone out and the sea was loud below him.",
        "Swahili": "Mlinzi alipanda ngazi kwa sababu taa ilikuwa imezimika na bahari ilikuwa na sauti kubwa chini yake.",
        "Python code": "def perplexity(counts, lines, order, alpha=1.0):\n    return math.exp(total / n)",
        "Numbers and IDs": "Invoice 4471 total 1,204.75 dated 2026-12-01 ref AB-99-0042",
    }
    for name, text in samples.items():
        counts = [len(encode(text, trained[n])) for n in (50, 150, 400)]
        print(f"{name:>16}: chars {len(text):>3}  tokens {counts}")

    unseen = "The keeper climbed the argument because the lamp had gone cold."
    print("\nunseen sentence ->", encode(unseen, trained[150]))
    print("round trip ok:", decode(encode(unseen, trained[150])) == unseen)
