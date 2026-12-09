"""
Task 17: Minimum Window Substring

Given two strings s and t, return the minimum window substring of s that contains all the characters of t (including duplicates). If there is no such substring, return an empty string.

Example:
    minimum_window_substring(s="ADOBECODEBANC", t="ABC") -> "BANC"

Args:
    s (str): The source string (0-indexed)
    t (str): The target string (0-indexed)

Returns:
    str: The minimum window substring containing all characters of t
"""
import sys

def minimum_window_substring(s: str, t: str) -> str:
    minlen = sys.maxsize
    minwindow = ''

    for i in range(0, len(s)):
        for j in range(i, len(s)):
            substr = s[i:j+1]
            if all_t_present(substr, t):
                if minlen > len(substr):
                    minlen = len(substr)
                    minwindow = substr
    return minwindow

def all_t_present(substr, t):

    for char in t:
        if substr.count(char) < t.count(char):
            return False

    return True