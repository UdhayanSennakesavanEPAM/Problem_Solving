"""
Task 10: 3Sum

Given nums, return all unique triplets [nums[i], nums[j], nums[k]] such that they sum to zero (0-indexed).

Example:
    three_sum(nums=[-1,0,1,2,-1,-4]) -> [[-1,-1,2],[-1,0,1]]

Args:
    nums (list[int]): List of integers (0-indexed)

Returns:
    list[list[int]]: List of triplets that sum to zero
"""

def three_sum(nums: list[int]) -> list[list[int]]:

    res = set()
    for i in range(len(nums)-2):
        for j in range(i+1, len(nums)-1):
            for k in range(j+1, len(nums)):
                total = nums[i] + nums[j] + nums[k]
                if total == 0:
                    res.add(tuple(sorted([nums[i], nums[j], nums[k]])))

    return sorted([list(item) for item in res])


