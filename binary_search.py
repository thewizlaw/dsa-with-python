
"""Iterative binary search for ascending sorted sequences."""


def binary_search(nums, target):
    """Return the index of target, or -1 if it is not present.

    Time complexity: O(log n)
    Space complexity: O(1)
    """
    left = 0
    right = len(nums) - 1

    while left <= right:
        mid = left + (right - left) // 2

        if nums[mid] == target:
            return mid
        elif nums[mid] < target:
            left = mid + 1
        else:
            right = mid - 1

    return -1


if __name__ == "__main__":
    numbers = [1, 3, 5, 7, 9, 11]
    target = 7
    print(binary_search(numbers, target))
