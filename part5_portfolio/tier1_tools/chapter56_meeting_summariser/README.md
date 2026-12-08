# Chapter 56 — Project 3: Meeting summariser

Parses WebVTT or plain speaker-labelled transcripts and extracts candidate decisions, action items and open questions. Each extracted item carries an exact evidence quote and (when available) a timestamp. Quote presence is checked; quote presence alone does not prove that the quote logically supports the interpretation.

```bash
PYTHONPATH=. python -m meeting_summariser.cli sample_meeting.vtt --demo --out outputs/meeting-notes.md
python -m pytest -q
```

Demo mode is deterministic and offline. It does not call a language model.
