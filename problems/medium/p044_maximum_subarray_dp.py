"""
Task 44: Maximum Subarray (DP)

Given nums, return the largest sum of a contiguous subarray (0-indexed).

Example:
    maximum_subarray_dp(nums=[-2,1,-3,4,-1,2,1,-5,4]) -> 6  # [4,-1,2,1]
    maximum_subarray_dp(nums=[1]) -> 1

Args:
    nums (list[int]): List of integers (0-indexed)

Returns:
    int: Maximum subarray sum
"""

def maximum_subarray_dp(nums: list[int]) -> int:
    res = []
    max_sum = float('-inf')

    for i in range(len(nums)):
        sum = nums[i]
        if sum > max_sum:
            res = nums[i]
            max_sum = sum
        for j in range(i+1, len(nums)):
            sum += nums[j]
            if sum > max_sum:
                res = nums[i:j+1]
                max_sum = sum

    return max_sum


