# Chapter 62 — Project 9: Autonomous research agent

A local research evidence tool. It extracts text from `.md`/`.txt` files and optional text-based PDFs, retrieves source passages, validates source/page/quote presence, and creates a report that separates verified quote matches from rejected claims.

```bash
PYTHONPATH=. python -m research_agent.cli "How should retrieval quality and answer faithfulness be evaluated?" --demo --out outputs/research_report.md
python -m pytest -q
```

PDF extraction requires `pypdf`. The quote check verifies literal presence, not whether the source logically supports the claim. A human must inspect the original page and surrounding context.
