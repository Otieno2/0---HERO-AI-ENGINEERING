from pathlib import Path

from research_agent.core import SourcePage, retrieve, verify_claims


def test_retrieval_returns_matching_source():
    pages = [SourcePage("A", "Paper A", "a.md", 1, "Method", "Recall at five measures relevant results found in top five."),
             SourcePage("B", "Paper B", "b.md", 1, "Intro", "The weather is sunny.")]
    assert retrieve(pages, "recall relevant results")[0].source_id == "A"


def test_claim_requires_source_page_and_exact_quote():
    page = SourcePage("A", "Paper A", "a.md", 4, "Method", "Recall at five measures relevant results.")
    good, bad = verify_claims([{"claim":"Recall metric", "source_id":"A", "page":4, "quote":"Recall at five measures relevant results."}], [page])
    assert len(good) == 1 and not bad
    good, bad = verify_claims([{"claim":"made up", "source_id":"A", "page":9, "quote":"not here"}], [page])
    assert not good and len(bad) == 1
