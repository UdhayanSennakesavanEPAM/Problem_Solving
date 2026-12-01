"""
Task 2: Trapping Rain Water

Given an array height representing elevation map, compute how much water it can trap after raining.

Example:
    trapping_rain_water(height=[0,1,0,2,1,0,1,3,2,1,2,1]) -> 6
    trapping_rain_water(height=[4,2,0,3,2,5]) -> 9

Args:
    height (list[int]): Elevation map (0-indexed)

Returns:
    int: Total units of trapped water
"""

def trapping_rain_water(height: list[int]) -> int:

    left_max = []
    right_max = []
    max =  height[0]
    for i in range(0, len(height)):
        if height[i] > max:
            max = height[i]
        left_max.append(max)


    max = height[len(height)-1]
    for i in range(len(height)-1, -1, -1):
        if height[i] > max:
            max = height[i]
        right_max.append(max)

    right_max.reverse()

    res = 0

    for i in range(0, len(height)):
        res += (min(left_max[i], right_max[i]) - height[i])

    return res
    # TODO: implement
    pass
