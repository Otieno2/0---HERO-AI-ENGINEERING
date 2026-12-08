# Chapter 54 — Project 1: Document Q&A application

A small local document question-answering service. The default implementation is deterministic and extractive: it searches indexed passages and returns quoted evidence with a source label. It abstains when no passage reaches the threshold. This makes the starter runnable without downloading a model.

## Setup and run

```bash
python -m venv .venv
# activate the environment, then:
python -m pip install -r requirements.txt
python -m uvicorn document_qa.api:app --app-dir backend --host 127.0.0.1 --port 8000
```

Open `http://127.0.0.1:8000/`. Upload `sample_policy.md`, then ask a question such as “How should a suspected credential disclosure be reported?”.

## API

- `GET /health/live`
- `GET /v1/documents`
- `POST /v1/documents` (multipart field `file`)
- `POST /v1/question` with `{"question":"..."}`

If `HERO_API_TOKEN` is set, send it in `X-API-Key`. The browser does not persist the token. The server enforces extension and size limits independently of the browser.

## Tests

From this folder: `python -m pytest -q`.

## Limits

The default retrieval is a transparent lexical baseline, not semantic embedding search. The optional `chroma_adapter.py` demonstrates Chroma persistence but is not used by the default API. The default answer quotes retrieved text; it does not claim that the evidence logically entails the answer. PDF OCR is not included. Do not upload sensitive documents to a shared or public server.
