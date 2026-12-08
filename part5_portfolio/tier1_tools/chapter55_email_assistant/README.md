# Chapter 55 — Project 2: AI email assistant

Reads a saved `.eml` file and creates a reply **draft**. It never connects to an inbox and never sends email. The deterministic `--demo` path works offline with the standard library.

```bash
PYTHONPATH=. python -m email_assistant.cli sample_message.eml --goal "Ask Pat to confirm the date and whether participants need laptops." --demo --out outputs/email-reply-draft.md
python -m pytest -q
```

For a local model, install the repository root package, set `HERO_CHAT_MODEL` and start Ollama, then omit `--demo`. Review every draft before sending it from your normal mail client.
