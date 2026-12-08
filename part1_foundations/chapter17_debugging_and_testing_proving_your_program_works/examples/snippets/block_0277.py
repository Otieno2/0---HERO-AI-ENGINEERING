import unittest


def chunk(items, size):
    if size <= 0:
        raise ValueError("size must be positive")
    return [items[i:i + size] for i in range(0, len(items), size)]


class TestChunk(unittest.TestCase):
    def test_empty_list(self):
        self.assertEqual(chunk([], 3), [])

    def test_single_chunk(self):
        self.assertEqual(chunk([1, 2], 3), [[1, 2]])

    def test_exact_multiple(self):
        self.assertEqual(chunk([1, 2, 3, 4], 2), [[1, 2], [3, 4]])

    def test_with_remainder(self):
        self.assertEqual(chunk([1, 2, 3, 4, 5], 2), [[1, 2], [3, 4], [5]])

    def test_invalid_size(self):
        with self.assertRaises(ValueError):
            chunk([1, 2, 3], 0)

    def test_no_data_is_lost(self):
        items = list(range(7))
        flattened = [x for c in chunk(items, 3) for x in c]
        self.assertEqual(flattened, items)


if __name__ == "__main__":
    unittest.main()
