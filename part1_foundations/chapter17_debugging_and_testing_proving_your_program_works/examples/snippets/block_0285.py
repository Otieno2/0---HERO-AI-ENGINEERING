import unittest

from chunker import chunk


class TestChunk(unittest.TestCase):
    def test_empty(self):
        self.assertEqual(chunk([], 3), [])

    def test_single_chunk(self):
        self.assertEqual(chunk([1, 2], 3), [[1, 2]])

    def test_exact_multiple(self):
        self.assertEqual(chunk([1, 2, 3, 4], 2), [[1, 2], [3, 4]])

    def test_remainder(self):
        self.assertEqual(chunk([1, 2, 3, 4, 5], 2), [[1, 2], [3, 4], [5]])

    def test_smallest_failing_case(self):
        self.assertEqual(chunk([1, 2, 3, 4], 3), [[1, 2, 3], [4]])

    def test_invalid_size(self):
        with self.assertRaises(ValueError):
            chunk([1, 2, 3], 0)

    def test_no_data_lost_invariant(self):
        items = list(range(17))
        flattened = [x for c in chunk(items, 5) for x in c]
        self.assertEqual(flattened, items)


if __name__ == "__main__":
    unittest.main()
