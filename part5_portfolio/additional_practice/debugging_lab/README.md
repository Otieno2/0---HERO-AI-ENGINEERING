# Debugging Lab — Deliberately Faulty Starters

This folder contains intentionally broken copies of a small part of the additional practice projects. The faults are teaching material, not accidental defects in the clean reference projects.

## Ground rules

- Work only in a debugging exercise folder; do not copy the buggy file over the clean reference implementation.
- Read `ISSUE.md` and reproduce the symptom before editing code.
- Run the provided test and keep the assertion meaningful. Do not delete a failing assertion to make the suite green.
- Use a debugger, print/log statements or a minimal reproduction to inspect the values at the point of failure.
- Make the smallest safe change, rerun all tests, and explain the cause in your own words.
- No solutions are included in this learner pack.

## Exercises

| Exercise | Related clean project | Main concept | Expected initial state |
|---|---|---|---|
| `01_csv_duplicate_bug/` | Project 10 | normalisation and duplicate detection | at least one acceptance test fails |
| `02_ticket_priority_bug/` | Project 11 | ordering categorical severity | at least one acceptance test fails |
| `03_rag_mrr_bug/` | Project 12 | one-based ranking metrics and edge cases | tests fail, including a top-result edge case |

Run one at a time from its folder:

```bash
cd 01_csv_duplicate_bug
python -m pytest -q
```

A non-zero test result is expected until the bug is repaired. The main repository test suite excludes this directory on purpose. Once a learner fixes an exercise, they should run the local tests again and write a short debugging report containing: symptom, reproduction, root cause, correction, regression test and remaining risk.

**Instructor/publisher note:** these are intentionally defective training artifacts. Keep them labelled as such if distributing them. Do not merge their code into the clean portfolio projects.
