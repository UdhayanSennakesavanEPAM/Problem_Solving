"""
Task 18: Decode String

Given an encoded string s, return its decoded string. The encoding rule is: k[encoded_string], where the encoded_string inside the square brackets is repeated exactly k times.

Example:
    decode_string(s="3[a2[c]]") -> "accaccacc"

Args:
    s (str): The encoded string (0-indexed)

Returns:
    str: The decoded string
"""

def decode_string(s: str) -> str:

    num_list = []
    char_list = []
    num = 0

    for char in s:
        if char.isdecimal():
            num = num * 10 + int(char)
        elif char.isalpha():
            char_list.append(char)
        elif char == '[':
            char_list.append(char)
            num_list.append(num)
            num = 0
        else:
            count = num_list.pop()
            temp = ""

            while char_list and char_list[-1] != '[':
                temp = char_list.pop() + temp

            char_list.pop()
            temp = temp * count

            char_list.extend(temp)

    return "".join(char_list)


