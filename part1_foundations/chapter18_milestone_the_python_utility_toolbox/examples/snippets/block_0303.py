import unittest

from toolbox.textstats import line_count, top_words, word_count, words


class TestWords(unittest.TestCase):
    def test_strips_punctuation_and_case(self):
        self.assertEqual(words("Hello, World!"), ["hello", "world"])

    def test_empty(self):
        self.assertEqual(words(""), [])

    def test_non_ascii(self):
        self.assertEqual(words("Café"), ["caf"])


class TestCounts(unittest.TestCase):
    def test_line_count(self):
        self.assertEqual(line_count("a\nb\nc"), 3)

    def test_line_count_trailing_newline(self):
        self.assertEqual(line_count("a\nb\n"), 2)

    def test_word_count(self):
        self.assertEqual(word_count("one two  three"), 3)


class TestTopWords(unittest.TestCase):
    def test_ranking_and_tiebreak(self):
        text = "b a a c c"
        self.assertEqual(top_words(text, 2), [("a", 2), ("c", 2)])

    def test_limits(self):
        self.assertEqual(len(top_words("a b c d", 2)), 2)


if __name__ == "__main__":
    unittest.main()
