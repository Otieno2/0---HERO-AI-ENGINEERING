# mltoolkit/tests/test_metrics.py
import unittest

import numpy as np

from mltoolkit.core.metrics import classification_scores, regression_scores, rmse


class TestRegression(unittest.TestCase):
    def test_rmse_perfect(self):
        self.assertEqual(rmse([1, 2, 3], [1, 2, 3]), 0.0)

    def test_rmse_known_value(self):
        # residuals -2, 0, +2 -> mean square 8/3 -> rmse sqrt(8/3)
        self.assertAlmostEqual(rmse([1, 2, 3], [3, 2, 1]), np.sqrt(8 / 3), places=6)

    def test_r2_of_mean_predictor_is_zero_on_same_sample(self):
        y = [1.0, 2.0, 3.0, 4.0]
        scores = regression_scores(y, [2.5, 2.5, 2.5, 2.5])
        self.assertAlmostEqual(scores["r2"], 0.0, places=9)


class TestClassification(unittest.TestCase):
    def test_all_wrong_positive_class_gives_zero_recall(self):
        y_true = [0, 0, 1, 1]
        y_pred = [1, 1, 1, 1]
        scores = classification_scores(y_true, y_pred, positive=0)
        self.assertEqual(scores["recall_positive"], 0.0)
        self.assertEqual(scores["precision_positive"], 0.0)
        self.assertAlmostEqual(scores["accuracy"], 0.5)

    def test_perfect_predictions(self):
        scores = classification_scores([0, 1, 0], [0, 1, 0], positive=0)
        self.assertEqual(scores["recall_positive"], 1.0)
        self.assertEqual(scores["f1_macro"], 1.0)


if __name__ == "__main__":
    unittest.main()
