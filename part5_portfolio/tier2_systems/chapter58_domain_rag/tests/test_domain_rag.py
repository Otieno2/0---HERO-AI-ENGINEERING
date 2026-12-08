import json
from pathlib import Path

import pytest

from domain_rag.core import DomainIndex, answer_from_evidence, load_metadata, make_passages


def test_metadata_requires_unique_ids_and_valid_tier(tmp_path):
    p = tmp_path / "meta.json"
    p.write_text(json.dumps([{"file":"x.md","source_id":"a","title":"X","domain":"d","trust_tier":"unknown"}]))
    with pytest.raises(ValueError): load_metadata(p)


def test_ingest_and_domain_filter(tmp_path):
    corpus = tmp_path / "corpus"; corpus.mkdir()
    (corpus / "a.md").write_text("Report suspected credential disclosure immediately.")
    (corpus / "b.md").write_text("Students can borrow a laptop.")
    meta = tmp_path / "meta.json"
    meta.write_text(json.dumps([
        {"file":"a.md","source_id":"A","title":"Incident","domain":"it","trust_tier":"primary","effective_date":"2026-01-01"},
        {"file":"b.md","source_id":"B","title":"Loan","domain":"library","trust_tier":"primary","effective_date":"2026-01-01"}
    ]))
    index = DomainIndex(tmp_path / "index.json")
    index.ingest(corpus, meta)
    results = index.retrieve("credential disclosure", domain="it")
    assert len(results) == 1 and results[0]["source_id"] == "A"


def test_archive_excluded_unless_requested():
    from domain_rag.core import Passage
    index = DomainIndex(Path("unused.json"))
    index.passages = [Passage("1","a","archived","it","archive","2020-01-01","Report incident when convenient")]
    assert index.retrieve("report incident") == []
    assert len(index.retrieve("report incident", include_archive=True)) == 1


def test_abstention_when_no_match():
    result = answer_from_evidence("missing", [])
    assert result["status"] == "ABSTAINED"
