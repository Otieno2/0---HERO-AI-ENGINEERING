# Project 14 — PII Scanner and Redaction Auditor

**Purpose:** demonstrate a local, explainable scan for a few common sensitive-text patterns and create a redacted copy. It is designed for learning about privacy boundaries, not for certifying that a document is safe to share.

## Run

```bash
python -m pytest -q
python -m pii_auditor.cli sample_data/sample_note.txt
```

Python standard library only. The sample uses synthetic values ending in `.test`.

## Detectors

- email-like strings;
- phone-number-like strings with 7–15 digits;
- strings that resemble common `sk-...` API tokens.

The command prints the redacted text and a count by finding type. It does not print the matched secret values to the audit summary. Use `--output PATH` to save the redacted copy.

## Exercises

1. Add a configurable detector for national ID formats relevant to a fictional dataset.
2. Write tests for overlapping matches and repeated values.
3. Add a machine-readable JSON findings report that includes positions but not raw values.
4. Create a review mode for possible false positives.

## Critical limitations

Regex detectors are incomplete and may produce false positives. This tool does not inspect images, embedded files, metadata, archives or hidden document layers. It does not guarantee anonymisation. Never rely on it as the only control before sharing sensitive material.
