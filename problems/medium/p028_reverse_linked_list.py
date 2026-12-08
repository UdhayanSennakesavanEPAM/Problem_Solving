"""
Task 28: Reverse Linked List

Problem statement:
Given head as input, implement a function that solves the problem as described.

Important: specify indexing in examples when relevant (0-indexed unless noted).

Examples:
    reverse_linked_list(head=[1,2,3,4,5] (0-indexed list to create linked list)) -> [5,4,3,2,1]

"""

def reverse_linked_list(head: list[int]) -> list[int]:  # return as list representation for stub:

    i = 0
    j = len(head)-1

    while i<j:
        temp = head[i]
        head[i] = head[j]
        head[j] = temp
        i += 1
        j -= 1


    return head

