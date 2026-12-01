"""
Task 7: Find Peak Element

Given an array nums, find a peak element and return its index (0-indexed). A peak element is an element that is strictly greater than its neighbors.

Example:
    find_peak_element(nums=[1,2,3,1]) -> 2
    find_peak_element(nums=[1,2,1,3,5,6,4]) -> 5

Args:
    nums (list[int]): List of integers (0-indexed)

Returns:
    int: Index of a peak element
"""

def find_peak_element(nums: list[int]) -> int:

    index = 0
    peak = nums[0]

    for i in range(1, len(nums)):
        if nums[i] > peak:
            peak = nums[i]
            index = i

    return index
    # TODO: implement
    pass
