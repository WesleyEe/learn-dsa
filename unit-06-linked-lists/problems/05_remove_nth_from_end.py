"""
Problem 5: Remove Nth Node From End of List

Given the head of a linked list and an integer `n`, remove the nth node
from the end of the list (1-indexed: n=1 means the last node), and
return the head. Do this in ONE pass.

Example:
    list: 1 -> 2 -> 3 -> 4 -> 5, n = 2
    result: 1 -> 2 -> 3 -> 5   (removed the 4, which is 2nd from the end)

    list: 1, n = 1
    result: None (empty list)

Constraints:
    - n is guaranteed valid (1 <= n <= length of list).
    - Must be a single pass — no counting the length first in a separate
      pass.

Your task:
    1. Use a dummy head (concepts.md section 2) — this problem can
       require removing the actual head node, and the dummy avoids
       special-casing that.
    2. Use the "kth-from-the-end in one pass" two-pointer trick from
       concepts.md section 3: advance one pointer `n` steps ahead first,
       then move both pointers together until the lead pointer falls off
       the end. Think carefully about exactly how many steps ahead to
       start the lead pointer, and from where (the dummy, or the real
       head?) so the trailing pointer lands on the node JUST BEFORE the
       one you need to remove.
    3. State final time and space complexity in a comment.
"""

from list_node import ListNode


# Time complexity of O(n) and space complexity of O(1)
def remove_nth_from_end(head: ListNode | None, n: int) -> ListNode | None:
    if head is None:
        return None
    if n == 0:
        return head

    back = ListNode()
    back.next = head
    front = head

    for _ in range(n):
        front = front.next

    while front is not None:
        back = back.next
        front = front.next

    if back.next is head:
        return head.next

    else:
        back.next = back.next.next
        return head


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

    assert _to_list(remove_nth_from_end(_build([1, 2, 3, 4, 5]), 2)) == [1, 2, 3, 5]
    assert remove_nth_from_end(_build([1]), 1) is None
    assert _to_list(remove_nth_from_end(_build([1, 2]), 1)) == [1]
    assert _to_list(remove_nth_from_end(_build([1, 2]), 2)) == [2]
    print("All sample tests passed.")
