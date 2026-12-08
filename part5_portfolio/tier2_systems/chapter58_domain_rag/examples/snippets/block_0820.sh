export HERO_EMBED_MODEL="YOUR_INSTALLED_EMBEDDING_MODEL"
export HERO_CHAT_MODEL="YOUR_INSTALLED_CHAT_MODEL"

PYTHONPATH=.:chapter58_domain_rag python -m domain_rag.cli ingest \
  --corpus chapter58_domain_rag/sample_corpus \
  --metadata chapter58_domain_rag/sample_corpus/metadata.json
