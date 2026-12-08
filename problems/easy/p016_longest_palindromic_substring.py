"""
Task 16: Longest Palindromic Substring

Given s, return the longest palindromic substring in s (0-indexed).

Example:
    longest_palindromic_substring(s="babad") -> "bab"  # or "aba"
    longest_palindromic_substring(s="cbbd") -> "bb"

Args:
    s (str): Input string (0-indexed)

Returns:
    str: Longest palindromic substring
"""

def longest_palindromic_substring(s: str) -> str:
    max_leng = 0
    pallindrom = ""

    for i in range(0, len(s)):
        sub_string = []
        for j in range(i, len(s)):
            sub_string.append(s[j])
            if is_palindrom(sub_string):
                if max_leng < len(sub_string):
                    pallindrom = s[i:j+1]
                    max_leng = len(pallindrom)

    return pallindrom
    

def is_palindrom(sub_string):
    i = 0
    j = len(sub_string)-1

    while i < j:
        if sub_string[i] != sub_string[j]:
            return False
        else:
            i += 1
            j -= 1

    return True
