"""
Task 31: Daily Temperatures

Given a list of daily temperatures, return a list such that, for each day in the input,
tells you how many days you would have to wait until a warmer temperature.
If there is no future day for which this is possible, put 0 for that day.

Example:
    daily_temperatures([73, 74, 75, 71, 69, 72, 76, 73]) -> [1, 1, 4, 2, 1, 1, 0, 0]
    daily_temperatures([30, 40, 50, 60]) -> [1, 1, 1, 0]
"""

from typing import Any, List

def daily_temperatures(temperatures: List[int]) -> List[int]:

    res = []
    for i in range(len(temperatures)):
        count = 1
        for j in range(i+1, len(temperatures)):
            if temperatures[j] > temperatures[i]:
                res.append(count)
                break
            else:
                count += 1
        if j == len(temperatures)-1:
            res.append(0)

    return res