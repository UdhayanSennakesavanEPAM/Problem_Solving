"""
Task 5: Product of Array Except Self

Given an array nums, return an array output such that output[i] is equal to the product of all the elements of nums except nums[i].

Example: 1, 2, 6, 24   :  4, 12, 24, 24
    product_of_array_except_self(nums=[1,2,3,4]) -> [24,12,8,6]
    product_of_array_except_self(nums=[-1,1,0,-3,3]) -> [0,0,9,0,0]

Args:
    nums (list[int]): List of integers (0-indexed)

Returns:
    list[int]: Product of array except self
"""

def product_of_array_except_self(nums: list[int]) -> list[int]:

    prefix = [nums[0]]
    suffix = [nums[len(nums)-1]]

    for i in range(1, len(nums)):
        prefix[i] = nums[i] * prefix

    for i in range(len(nums)-2, -1, -1):
        suffix.append(nums[i] * suffix[len(suffix)-1])

    suffix.reverse()
    res = []
    for i in range(len(nums)):
        if i==0:
            res.append(suffix[i])
        elif i==len(nums)-1:
            res.append(prefix[i])
        else:
            res.append(prefix[i-1] * suffix[i+1])

    return res
    # TODO: implement
    pass
