"""
Task 3: Merge Intervals

Given a list of intervals where intervals[i] = [start_i, end_i], merge all overlapping intervals and return a list of the merged intervals (0-indexed).

Example:
    merge_intervals(intervals=[[1,3],[2,6],[8,10],[15,18]]) -> [[1,6],[8,10],[15,18]]
    merge_intervals(intervals=[[1,4],[4,5]]) -> [[1,5]]

Args:
    intervals (list[list[int]]): List of intervals (0-indexed)

Returns:
    list[list[int]]: Merged intervals
"""

def merge_intervals(intervals: list[list[int]]) -> list[list[int]]:

    temp = intervals[0]
    res = []

    for i in range(1, len(intervals)):

        curr = intervals[i]

        if curr[0] < temp[1]:
            temp[1] = curr[1]

        else:
            res.append(temp)
            temp = curr

    res.append(temp)

    return res