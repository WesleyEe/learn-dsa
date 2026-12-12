"""
Problem 3: Detect Cycle in a Linked List

Given the head of a linked list, determine whether it contains a cycle
(some node's `.next` eventually points back to a node already visited).

Example:
    1 -> 2 -> 3 -> 4 -> back to 2   (cycle) -> True
    1 -> 2 -> 3 -> None              (no cycle) -> False

Constraints:
    - Must run in O(n) time and O(1) extra space — no using a set/dict to
      track visited nodes (that works and is O(n) space, but the point
      of this problem is Floyd's cycle detection specifically).

Your task:
    1. Use the slow/fast pointer technique from concepts.md section 3:
       `slow` moves 1 step at a time, `fast` moves 2 steps at a time.
    2. If `fast` (or `fast.next`) hits None, there's no cycle — return
       False.
    3. If `slow` and `fast` ever point to the SAME node, there's a cycle
       — return True.
    4. State final time and space complexity in a comment, and in a
       sentence explain WHY a cycle guarantees slow and fast eventually
       meet (hint: think about the gap between them shrinking by 1 each
       step once both are inside the cycle).
"""

from list_node import ListNode


# Time complexity of O(n) and space complexity of O(1)
# The gap between slow and fast inside the cycle shrink by exactly 1 each step (since fast gains 2 and slow gains 1), so it can never "jump over" a meeting point
def has_cycle(head: ListNode | None) -> bool:

    if head is None or head.next is None:
        return False

    slow = head.next
    fast = head.next.next

    while fast:
        if slow is fast:
            return True

        slow = slow.next
        if fast.next:
            fast = fast.next.next
        else:
            return False

    return False


def _build_with_cycle(values: list, pos: int) -> ListNode | None:
    """Helper: builds a linked list from values, then links the last
    node's .next back to the node at index `pos` (or leaves it None if
    pos is -1). Used only for building test cases."""
    if not values:
        return None
    nodes = [ListNode(v) for v in values]
    for i in range(len(nodes) - 1):
        nodes[i].next = nodes[i + 1]
    if pos != -1:
        nodes[-1].next = nodes[pos]
    return nodes[0]


if __name__ == "__main__":
    assert has_cycle(_build_with_cycle([3, 2, 0, -4], 1)) is True
    assert has_cycle(_build_with_cycle([1, 2], 0)) is True
    assert has_cycle(_build_with_cycle([1], -1)) is False
    assert has_cycle(_build_with_cycle([], -1)) is False
    assert has_cycle(_build_with_cycle([1, 2, 3], -1)) is False
    print("All sample tests passed.")
