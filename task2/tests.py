import unittest
import math
import json
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from factorial import calculate_factorial, save_result, load_history


class TestCalculateFactorial(unittest.TestCase):
    """Тесты для функции calculate_factorial."""

    def test_factorial_zero(self):
        self.assertEqual(calculate_factorial(0), 1)

    def test_factorial_one(self):
        self.assertEqual(calculate_factorial(1), 1)

    def test_factorial_small(self):
        self.assertEqual(calculate_factorial(5), 120)

    def test_factorial_large(self):
        self.assertEqual(calculate_factorial(10), 3628800)

    def test_factorial_very_large(self):
        result = calculate_factorial(100)
        self.assertIsInstance(result, int)
        self.assertGreater(result, 0)


class TestSaveResult(unittest.TestCase):
    """Тесты для функции save_result."""

    def setUp(self):
        self.test_file = "test_factorial_history.json"

    def tearDown(self):
        if os.path.exists(self.test_file):
            os.remove(self.test_file)

    def test_save_result_creates_file(self):
        save_result(5, 120, self.test_file)
        self.assertTrue(os.path.exists(self.test_file))

    def test_save_result_writes_correct_data(self):
        save_result(5, 120, self.test_file)
        with open(self.test_file, "r") as f:
            data = json.load(f)
        self.assertEqual(len(data), 1)
        self.assertEqual(data[0]["number"], 5)
        self.assertEqual(data[0]["result"], 120)

    def test_save_result_appends(self):
        save_result(5, 120, self.test_file)
        save_result(3, 6, self.test_file)
        with open(self.test_file, "r") as f:
            data = json.load(f)
        self.assertEqual(len(data), 2)
        self.assertEqual(data[0]["number"], 5)
        self.assertEqual(data[1]["number"], 3)


if __name__ == "__main__":
    unittest.main()
