"""
Problem 2: Reverse a Linked List

Given the head of a singly linked list, reverse it and return the new
head.

Example:
    1 -> 2 -> 3 -> None  becomes  3 -> 2 -> 1 -> None

Your task:
    1. Iterative approach: walk through the list with three pointers
       (previous, current, next), reversing each `.next` pointer as you
       go. See concepts.md section 4 for the exact template — make sure
       you understand WHY you must save `curr.next` before overwriting
       it, not just copy the shape.
    2. (Optional stretch) Try the recursive version too, and compare its
       space complexity to the iterative one.
    3. State final time and space complexity in a comment.
"""

from list_node import ListNode


# Time complexity is O(n) and space complexity is O(1)
def reverse_list(head: ListNode | None) -> ListNode | None:

    if head is None:
        return None

    prev_node = None
    curr_node = head

    while curr_node:
        next_node = curr_node.next
        curr_node.next = prev_node
        prev_node = curr_node
        curr_node = next_node

    return prev_node


# Recursive approach
# Time complexity of O(n) and space complexity of O(n) because of the call stack
def reverse_list_recursive(
    head: ListNode | None, prev: ListNode | None
) -> ListNode | None:

    if head is None:
        return None

    if head.next is None:
        head.next = prev
        return head

    curr = head
    next = curr.next
    curr.next = prev

    return reverse_list_recursive(next, curr)


if __name__ == "__main__":
    _LN = ListNode

    def _build(values):
        dummy = _LN()
        curr = dummy
        for v in values:
            curr.next = _LN(v)
            curr = curr.next
        return dummy.next

    def _to_list(head):
        out = []
        while head:
            out.append(head.val)
            head = head.next
        return out

    assert _to_list(reverse_list(_build([1, 2, 3]))) == [3, 2, 1]
    assert reverse_list(None) is None
    assert _to_list(reverse_list(_build([1]))) == [1]
    assert _to_list(reverse_list(_build([1, 2]))) == [2, 1]
    print("All sample tests passed.")
