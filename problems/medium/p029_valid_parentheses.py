"""
Task 29: Valid Parentheses

Given a string s containing only '(', ')', '{', '}', '[' and ']',
determine if the input string is valid.
An input string is valid if:
1. Open brackets are closed by the same type of brackets.
2. Open brackets are closed in the correct order.

Examples (0-indexed):
    valid_parentheses("()[]{}") -> True
    valid_parentheses("(]") -> False
    valid_parentheses("([{}])") -> True
"""

def valid_parentheses(s: str) -> bool:
    lst = []
    for char in s:
        if char == '(' or char == '[' or char == '{':
            lst.append(char)
        else:
            if not lst:
                return False
            prev = lst.pop()
            if char == ')' and prev != '(' or char == ']' and prev != '[' or char == '}' and prev != '{':
                return False

    return len(lst) == 0
