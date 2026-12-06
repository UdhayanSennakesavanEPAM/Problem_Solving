"""
Task 14: Longest Substring Without Repeating Characters

Given s, return the length of the longest substring without repeating characters (0-indexed).

Example:
    longest_substring_without_repeating_characters(s="abcabcbb") -> 3  # substring "abc"
    longest_substring_without_repeating_characters(s="bbbbb") -> 1

Args:
    s (str): Input string (0-indexed)

Returns:
    int: Length of longest substring without repeating characters
"""

def longest_substring_without_repeating_characters(s: str) -> int:

    max_length = 1
    temp = []
    left = 0

    for i in range(len(s)):
        if s[i] in temp:
            while s[i] in temp:
                temp.pop(0)
                left += 1

        temp.append(s[i])
        max_length = max(max_length, len(temp))

    return max_length
