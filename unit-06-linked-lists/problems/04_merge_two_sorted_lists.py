"""
Problem 4: Merge Two Sorted Linked Lists

Given the heads of two sorted (ascending) linked lists, merge them into
one sorted linked list and return its head. You should splice together
the existing nodes (don't build brand new nodes).

Example:
    list1: 1 -> 2 -> 4
    list2: 1 -> 3 -> 4
    merged: 1 -> 1 -> 2 -> 3 -> 4 -> 4

Your task:
    1. This is the linked-list version of Unit 5's merge-sort merge
       step — same two-pointer idea, except now you're relinking `.next`
       pointers instead of appending to a new Python list.
    2. Use a dummy head (concepts.md section 2) to avoid special-casing
       which list's first node becomes the overall head.
    3. When one list runs out, splice in the rest of the other list
       directly (its remaining nodes are already sorted and already
       linked to each other — no need to walk them one at a time).
    4. State final time and space complexity in a comment.
"""

from list_node import ListNode


def merge_two_lists(
    list1: ListNode | None, list2: ListNode | None
) -> ListNode | None:
    pass


if __name__ == "__main__":

    def _build(values):
        dummy = ListNode()
        curr = dummy
        for v in values:
            curr.next = ListNode(v)
            curr = curr.next
        return dummy.next

    def _to_list(head):
        out = []
        while head:
            out.append(head.val)
            head = head.next
        return out

    assert _to_list(merge_two_lists(_build([1, 2, 4]), _build([1, 3, 4]))) == [
        1,
        1,
        2,
        3,
        4,
        4,
    ]
    assert _to_list(merge_two_lists(_build([]), _build([]))) == []
    assert _to_list(merge_two_lists(_build([]), _build([0]))) == [0]
    assert _to_list(merge_two_lists(_build([5]), _build([1, 2, 3]))) == [1, 2, 3, 5]
    print("All sample tests passed.")
