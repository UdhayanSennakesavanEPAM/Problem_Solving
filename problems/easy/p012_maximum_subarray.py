"""
Task 12: Maximum Subarray

Given nums, return the largest total of a contiguous subarray (0-indexed).

Example:
    maximum_subarray(nums=[-2,1,-3,4,-1,2,1,-5,4]) -> 6  # [4,-1,2,1]

Args:
    nums (list[int]): List of integers (0-indexed)

Returns:
    int: Maximum subarray total
"""
import sys

def maximum_subarray(nums: list[int]) -> int:
    max = -sys.maxsize-1
    res = []

    for i in range(0, len(nums)):
        total = nums[i]
        if total > max:
            res = nums[i:i+1]
            max = total

        for j in range(i+1, len(nums)):
            total += nums[j]
            if total > max:
                res = nums[i:j+1]
                max = total

    return sum(res)
    

