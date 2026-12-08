# Project 12 — RAG Retrieval Evaluation Lab

**Purpose:** evaluate whether a retrieval system ranks labelled relevant documents near the top of its result list. This project evaluates retrieval only; it does not score answer faithfulness or prove that a generated answer is correct.

## Run

```bash
python -m pytest -q
python -m rag_eval.cli sample_data/evaluation.json --k 3
```

Uses only the Python standard library.

## Metrics

- **Precision@k:** fraction of the top-k retrieved documents that are relevant.
- **Recall@k:** fraction of all known relevant documents found in the top k.
- **Hit@k:** whether at least one relevant document appears in the top k.
- **Reciprocal rank:** 1 divided by the one-based position of the first relevant result; zero when none is found.
- **MRR:** mean reciprocal rank across queries.

Queries with no labelled relevant documents are rejected rather than silently included in recall calculations.

## Exercises

1. Implement nDCG@k and compare it with MRR.
2. Add query-level output so failures can be inspected, not just averaged.
3. Create a baseline and a revised retrieval run, then compare the same frozen evaluation set.
4. Add tests that protect against duplicate document IDs in a retrieved list.

## Good evaluation practice

Keep the test queries and relevance labels separate from prompts used to tune the retriever. Report dataset size and limitations. An average score can hide a query that fails badly. Do not use a tiny synthetic dataset to make claims about production quality.
