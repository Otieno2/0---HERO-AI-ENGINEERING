from pathlib import Path

from chapter63_capstone.core import load_text_files, select_evidence


def test_capstone_retrieves_evidence():
    folder = Path(__file__).parents[1] / "data" / "sample_notes"
    results = select_evidence("what are embeddings vectors", load_text_files(folder))
    assert results and results[0].source == "vectors.txt"
