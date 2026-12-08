# Project 10 — CSV Data Quality Auditor

**Purpose:** inspect a CSV file and produce a deterministic list of data-quality findings before the file enters a downstream analysis or model-training workflow.

## Run

From this directory:

```bash
python -m pytest -q
python -m quality_auditor.cli sample_data/students.csv --required student_id,email,score --unique student_id,email --case-insensitive-unique email --range score:0:100
```

No third-party package or internet connection is required. Python 3.11+ is recommended.

## What it checks

- required fields that are missing or blank;
- duplicate values across one or more configured unique-key columns;
- values that cannot be parsed as numbers;
- numeric values outside configured inclusive ranges;
- malformed rows with a different number of fields from the header.

The command exits with code `0` when no findings exist and `1` when findings are reported. The supplied `students.csv` intentionally contains a duplicate email, a blank email, a non-numeric score and an out-of-range score, so the sample command is expected to exit with code `1` while printing those findings. `--range COLUMN:MIN:MAX` may be repeated.

## Exercises

1. Add a check for a date column in ISO `YYYY-MM-DD` format.
2. Add a `--json-report` option.
3. Explain why the unique-key normalisation policy matters for email addresses versus case-sensitive identifiers.
4. Add tests for a missing file, empty file, duplicate header and quoted commas.
5. Decide which identifier columns are case-sensitive; use `--case-insensitive-unique` only where the data policy requires it.

## Limitations

This is a small CSV validator, not a full data-governance platform. It does not infer business meaning, validate against a remote database, or silently repair input. It reports issues so a person can decide what to do.
