import importlib.util
import unittest
from pathlib import Path

MODULE_PATH = Path(__file__).resolve().parents[1] / "3sum.py"
SPEC = importlib.util.spec_from_file_location("three_sum_module", MODULE_PATH)
three_sum_module = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(three_sum_module)
three_sum = three_sum_module.three_sum


class TestThreeSum(unittest.TestCase):

    def normalize(self, result):
        return sorted(tuple(sorted(triplet)) for triplet in result)

    def test_basic_example(self):
        nums = [-1, 0, 1, 2, -1, -4]
        expected = [(-1, -1, 2), (-1, 0, 1)]
        self.assertEqual(self.normalize(three_sum(nums)), expected)

    def test_multiple_valid_triplets(self):
        nums = [-2, -1, 0, 1, 2, 3]
        expected = [(-2, -1, 3), (-2, 0, 2), (-1, 0, 1)]
        self.assertEqual(self.normalize(three_sum(nums)), expected)

    def test_all_zeroes(self):
        self.assertEqual(self.normalize(three_sum([0, 0, 0, 0])), [(0, 0, 0)])

    def test_duplicate_triplets_are_removed(self):
        nums = [-1, -1, -1, 0, 1, 1, 1]
        result = three_sum(nums)
        self.assertEqual(len(result), len(set(result)))
        self.assertEqual(self.normalize(result), [(-1, 0, 1)])

    def test_no_valid_triplet(self):
        self.assertEqual(three_sum([1, 2, 3, 4, 5]), [])

    def test_negative_and_positive_numbers(self):
        nums = [-5, -2, -1, 0, 1, 2, 5]
        expected = [(-5, 0, 5), (-2, 0, 2), (-1, 0, 1)]
        self.assertEqual(self.normalize(three_sum(nums)), expected)

    def test_empty_list(self):
        self.assertEqual(three_sum([]), [])

    def test_fewer_than_three_elements(self):
        self.assertEqual(three_sum([1, -1]), [])

    def test_exactly_three_elements(self):
        self.assertEqual(self.normalize(three_sum([-1, 0, 1])), [(-1, 0, 1)])

    def test_input_is_not_modified(self):
        nums = [-1, 0, 1, 2, -1, -4]
        original = nums.copy()
        three_sum(nums)
        self.assertEqual(nums, original)


if __name__ == "__main__":
    unittest.main()
