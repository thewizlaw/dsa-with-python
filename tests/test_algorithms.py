import unittest

from twosum import two_sum
from valid_para import Solution
from climbing import stairs


class TestTwoSum(unittest.TestCase):
    def test_finds_pair(self):
        self.assertEqual(two_sum([2, 7, 11, 15], 9), (0, 1))

    def test_handles_duplicate_values(self):
        self.assertEqual(two_sum([3, 3], 6), (0, 1))

    def test_returns_empty_list_when_no_pair_exists(self):
        self.assertEqual(two_sum([1, 2, 3], 10), [])


class TestValidParentheses(unittest.TestCase):
    def setUp(self):
        self.solution = Solution()

    def test_accepts_valid_nested_brackets(self):
        self.assertTrue(self.solution.isValid("{[()]}"))

    def test_rejects_mismatched_brackets(self):
        self.assertFalse(self.solution.isValid("(]"))

    def test_accepts_empty_string(self):
        self.assertTrue(self.solution.isValid(""))


class TestClimbingStairs(unittest.TestCase):
    def test_base_cases(self):
        self.assertEqual(stairs(0), 1)
        self.assertEqual(stairs(1), 1)

    def test_calculates_larger_input(self):
        self.assertEqual(stairs(5), 8)


if __name__ == "__main__":
    unittest.main()
