"""
Problem 1: Build & Traverse

Implement two helpers you'll reuse throughout this unit:
    1. `build_linked_list(values)` — given a Python list of values, build
       and return the head of a singly linked list containing those
       values in order. Return None for an empty list.
    2. `linked_list_to_list(head)` — given the head of a linked list,
       return a Python list of its values in order (the inverse of #1).

Example:
    head = build_linked_list([1, 2, 3])
    linked_list_to_list(head) -> [1, 2, 3]
    build_linked_list([]) -> None
    linked_list_to_list(None) -> []

Your task:
    1. For `build_linked_list`: create nodes one at a time, linking each
       to the next. Consider using a dummy head to avoid special-casing
       the first node (see concepts.md section 2).
    2. For `linked_list_to_list`: walk the list with a pointer until you
       hit `None`, collecting values as you go.
    3. State final time and space complexity for both in a comment.
"""

from list_node import ListNode


# Time complexity is O(n) and space complexity is O(n)
def build_linked_list(values: list) -> ListNode | None:

    if len(values) == 0:
        return None

    head_node = ListNode(values[0])
    curr_node = head_node

    for idx in range(1, len(values)):
        next_node = ListNode(values[idx])
        curr_node.next = next_node
        curr_node = next_node

    return head_node


# Time complexity is O(n) and space complexity is O(n)
def linked_list_to_list(head: ListNode | None) -> list:

    if head is None:
        return []

    result = [head.val]

    curr_node = head.next

    while curr_node is not None:
        result.append(curr_node.val)
        curr_node = curr_node.next

    return result


if __name__ == "__main__":
    head = build_linked_list([1, 2, 3])
    assert linked_list_to_list(head) == [1, 2, 3]
    assert build_linked_list([]) is None
    assert linked_list_to_list(None) == []
    assert linked_list_to_list(build_linked_list([5])) == [5]
    print("All sample tests passed.")
