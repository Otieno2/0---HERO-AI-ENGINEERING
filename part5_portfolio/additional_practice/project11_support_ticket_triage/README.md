# Project 11 — Support Ticket Triage Assistant

**Purpose:** transform a small support-ticket CSV into transparent priority and queue suggestions. The program explains which rules fired; it does not send replies, close tickets or make decisions without a human.

## Run

```bash
python -m pytest -q
python -m ticket_triage.cli sample_data/tickets.csv
```

Python standard library only. Python 3.11+ recommended.

## Rule summary

- Critical: explicit production outage, security incident or data-loss language.
- High: account access blocked or payment failure.
- Medium: degraded or intermittent behaviour.
- Low: other requests.

Queue suggestions are `security`, `operations`, `billing`, `access`, or `general`. Critical/high tickets receive shorter suggested response targets. Rules are illustrative and must be adapted to an organisation's documented policy.

## Exercises

1. Move the rules into a versioned JSON configuration file.
2. Add unit tests for conflicting signals (for example, a billing ticket that also reports a security breach).
3. Add a human-review reason and an explicit `needs_review` field.
4. Compare the rules with a labelled synthetic test set and report false positives/negatives.

## Limitation

This is not a trained classifier, production service-level policy, or replacement for security incident response. Never use it to suppress or downgrade a genuine incident.
