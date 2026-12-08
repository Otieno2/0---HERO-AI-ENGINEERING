# Additional Practice and Deliberate Debugging

The companion repository includes five extra practice projects beyond the nine portfolio projects described in the manuscript. They are designed to give readers more opportunities to apply the foundations, machine-learning evaluation, data handling, privacy and AI software-engineering concepts in new contexts.

## Extra projects

1. **CSV Data Quality Auditor** — validate schema, required values, uniqueness and numeric ranges before analysis.
2. **Support Ticket Triage Assistant** — apply transparent rules to suggest priority and routing while keeping a human responsible for the decision.
3. **RAG Retrieval Evaluation Lab** — calculate Precision@k, Recall@k, Hit@k and MRR against a frozen synthetic evaluation set.
4. **AI Usage Cost Monitor** — aggregate JSONL usage logs using a user-provided pricing table and compare estimated cost with a budget.
5. **PII Scanner and Redaction Auditor** — detect and redact a narrow set of common sensitive-text patterns locally.

All five default paths use the Python standard library and synthetic sample data. Their README files include run commands, tests, limitations and extension ideas. They live in `part5_portfolio/additional_practice/` and do not change the manuscript's original Projects 1–9 numbering.

## Why some projects contain deliberate bugs

Debugging is a core engineering skill. The separate `debugging_lab/` contains three intentionally faulty starter versions related to Projects 10, 11 and 12. Each has an issue report and acceptance tests that demonstrate the defect. Learners are expected to reproduce the problem, inspect the program state, find the root cause, make a minimal correction and keep the regression test.

**Important:** the debugging exercises are intentionally broken. They are not examples of the clean reference code and are excluded from the normal repository test suite. A failing test in a debugging folder is expected before the learner fixes it. The main root test suite should pass independently.

### Debugging workflow

1. Read the issue report and restate the expected behaviour.
2. Run the narrow failing test to reproduce the symptom.
3. Trace the inputs and intermediate values.
4. Form one hypothesis at a time; do not make several unrelated edits.
5. Fix the underlying cause rather than weakening the test.
6. Run the focused test, then the entire project test suite.
7. Record the symptom, cause, fix, regression test and any remaining limitation.

The buggy starter code is purposefully kept separate from clean production-style examples. The debugging exercises do not contain destructive file operations, real credentials, live customer data or automatic network actions.

## Scope and honest limitations

The extra projects are educational reference implementations, not commercial products. The ticket rules are illustrative rather than a service-level agreement; retrieval metrics do not measure answer faithfulness; cost rates are synthetic; and the PII scanner is not a complete privacy or security control. Follow each folder's README before adapting any example.
