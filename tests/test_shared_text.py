from hero_common.text import chunk_words, lexical_score, normalise


def test_normalise_and_score():
    assert normalise("  HELLO   World ") == "hello world"
    assert lexical_score("hello world", "Hello there") == 0.5


def test_chunk_overlap():
    chunks = chunk_words("one two three four five six", max_words=4, overlap_words=1)
    assert chunks == ["one two three four", "four five six"]
