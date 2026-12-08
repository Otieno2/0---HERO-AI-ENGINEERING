# Additional Practice Projects and Debugging Lab

These projects extend the nine portfolio projects in Chapters 54–62. They are **supplementary exercises**, not chapters already covered by the book. Each clean project is a small, self-contained application with synthetic sample data, tests, and instructions.

## How to work through this folder

1. Choose a project based on the concept you want to practise.
2. Read its `README.md` before running anything.
3. Run its tests first, then run the sample command.
4. Change one requirement and add a test before changing the implementation.
5. Record the design choice, edge case and limitation in your learning log.

The five clean reference projects are:

| Folder | Project | Main skills | Default requirements |
|---|---|---|---|
| `project10_csv_quality_auditor/` | CSV Data Quality Auditor | file handling, schema checks, validation, reports | Python standard library |
| `project11_support_ticket_triage/` | Support Ticket Triage | rules, prioritisation, queues, explainability | Python standard library |
| `project12_rag_evaluation_lab/` | RAG Retrieval Evaluation Lab | precision, recall, hit rate, MRR, evaluation discipline | Python standard library |
| `project13_ai_usage_cost_monitor/` | AI Usage Cost Monitor | JSONL, aggregation, pricing configuration, budgets | Python standard library |
| `project14_pii_redaction_auditor/` | PII Scanner and Redaction Auditor | regex, privacy boundaries, safe output handling | Python standard library |

## Deliberate debugging exercises

`debugging_lab/` contains **separate faulty starter copies** for Projects 10, 11 and 12. The faults are intentional. Each exercise has a short issue report and acceptance tests that are expected to fail before the learner fixes the code.

These buggy files are not imported by, and are not part of, the clean reference implementations. The root `pytest` command deliberately excludes the debugging lab so the main suite can remain green. Run an exercise explicitly from its own folder:

```bash
cd debugging_lab/01_csv_duplicate_bug
python -m pytest -q
```

A failing test is expected at the start. Do not simply delete or weaken the test. Reproduce the symptom, inspect the relevant inputs, identify the incorrect assumption, repair the code, and rerun the tests. The goal is to make the acceptance tests pass while preserving the stated behaviour.

The lab intentionally does **not** include a ready-made fix or answer key. Keep learner submissions separate from any instructor notes you may prepare later.

## Safe learning boundaries

- All supplied records and examples are fictional.
- Do not put real customer tickets, personal data, credentials or confidential documents into these exercises.
- The support-ticket project provides a transparent suggested queue and priority; a person remains responsible for decisions.
- The RAG evaluator measures ranking against labelled examples. It does not prove that generated answers are factually correct or supported by retrieved text.
- The cost monitor uses a sample pricing file. Its numbers are synthetic teaching values, not live provider prices.
- The PII scanner is a teaching aid, not a complete data-loss-prevention product. Regex detection can miss data and can flag harmless text.

## Suggested extension challenges

- Add a JSON report and a machine-readable exit code to Project 10.
- Add configurable queue policies and a review queue to Project 11.
- Add nDCG@k and per-query breakdowns to Project 12.
- Add CSV export and a monthly budget reset to Project 13.
- Add configurable detectors and a false-positive review file to Project 14.

For a broader explanation of how these supplementary projects and the intentional bugs fit into the learning path, see the repository root `README.md` and `ADDITIONAL_PRACTICE_AND_DEBUGGING.md`.
