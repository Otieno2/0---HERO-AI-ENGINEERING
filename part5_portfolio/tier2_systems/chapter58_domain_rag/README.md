# Chapter 58 — Project 5: Domain-specific RAG system

A metadata-aware local document retriever. It separates source identity, domain, trust tier and effective date; the default CLI is a deterministic lexical baseline with evidence citations and abstention. Optional Chroma and Ollama integrations are deliberately isolated.

```bash
PYTHONPATH=. python -m domain_rag.cli ingest --corpus sample_corpus --metadata sample_corpus/metadata.json
PYTHONPATH=. python -m domain_rag.cli ask --domain campus-it --question "How should suspected credential disclosure be reported?"
PYTHONPATH=. python -m domain_rag.cli ask --demo --question "How should a security incident be reported?"
python -m pytest -q
```

Default index is written to `data/domain_index.json`. Set `HERO_CHAT_MODEL` and run Ollama only when you explicitly want local model generation. The default answer remains retrieval-only. The sample corpus is synthetic and includes an archived, conflicting notice to teach source authority and date filtering.
