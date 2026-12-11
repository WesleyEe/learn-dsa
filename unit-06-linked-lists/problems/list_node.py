"""
Shared ListNode definition used across this unit's problems.
Import it with: from list_node import ListNode
"""


class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

    def __repr__(self):
        return f"ListNode({self.val})"
