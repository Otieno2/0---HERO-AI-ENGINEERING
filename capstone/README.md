# Part 7 — Chapter 63 capstone starter

This starter is intentionally small: read a folder of notes, retrieve candidate evidence and produce a source-labelled report. Extend it only after defining a real user, success criteria, evaluation set, privacy boundary and failure behaviour.

```bash
python -m pytest -q
cd capstone
PYTHONPATH=.. python -m chapter63_capstone.cli "vector database" --data data/sample_notes
```

The keyword retriever is a baseline, not a model. Add embeddings or generation only when an evaluation demonstrates why the added complexity helps.
