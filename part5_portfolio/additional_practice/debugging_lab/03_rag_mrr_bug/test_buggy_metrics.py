import pytest
from buggy_metrics import reciprocal_rank


def test_relevant_document_at_rank_one_has_reciprocal_rank_one():
    assert reciprocal_rank(["gold", "other"], {"gold"}) == 1.0


def test_relevant_document_at_rank_three_has_reciprocal_rank_one_third():
    assert reciprocal_rank(["x", "y", "gold"], {"gold"}) == pytest.approx(1 / 3)


def test_no_relevant_document_has_zero_reciprocal_rank():
    assert reciprocal_rank(["x", "y"], {"gold"}) == 0.0
