from pathlib import Path

import pytest

from document_qa.service import DocumentService


def test_ingest_and_retrieve_with_source(tmp_path: Path):
    service = DocumentService(tmp_path)
    count = service.add_document("policy.md", b"Report credential disclosure immediately to security.")
    assert count == 1
    result = service.ask("How do I report credential disclosure?")
    assert result["status"] == "RETRIEVED"
    assert result["sources"][0]["source"] == "policy.md"


def test_abstains_when_no_evidence(tmp_path: Path):
    service = DocumentService(tmp_path)
    service.add_document("policy.md", b"The library opens at nine.")
    result = service.ask("What is the network password?")
    assert result["status"] == "ABSTAINED"
    assert result["sources"] == []


def test_rejects_unsupported_extension(tmp_path: Path):
    service = DocumentService(tmp_path)
    with pytest.raises(ValueError):
        service.add_document("payload.exe", b"not allowed")


def test_persists_between_instances(tmp_path: Path):
    first = DocumentService(tmp_path)
    first.add_document("note.txt", b"A vector is a list of numbers.")
    second = DocumentService(tmp_path)
    assert second.list_documents() == [{"filename": "note.txt", "chunks": 1}]
