"""
Task 50: Median of Two Sorted Arrays

Given two sorted arrays nums1 and nums2, return the median of the two sorted arrays (0-indexed).

Example:
    median_of_two_sorted_arrays(nums1=[1,3], nums2=[2]) -> 2.0
    median_of_two_sorted_arrays(nums1=[1,2], nums2=[3,4]) -> 2.5

Args:
    nums1 (list[int]): First sorted array (0-indexed)
    nums2 (list[int]): Second sorted array (0-indexed)

Returns:
    float: Median value
"""

def median_of_two_sorted_arrays(nums1: list[int], nums2: list[int]) -> float:
    nums1.extend(nums2)
    res = 0.0
    nums1.sort()
    if len(nums1) % 2 == 0:
        res = ( nums1[len(nums1)//2] + nums1[len(nums1)//2] ) / 2
    else:
        res = nums1[(len(nums1)//2)]

    return res