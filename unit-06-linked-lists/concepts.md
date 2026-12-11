# Unit 6 — Linked Lists

## 1. What a linked list actually is

Unlike a Python `list` (which is really a dynamic array — contiguous
memory, O(1) index access), a **linked list** is a chain of separate
node objects, each holding a value and a pointer to the next node:

```python
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next
```

Key cost tradeoffs vs. a Python list:
- **No O(1) random access.** To reach the kth node you must walk from
  the head, one `.next` at a time — O(k).
- **O(1) insertion/deletion at a known position** (if you already have a
  pointer to the node before it) — no shifting elements like a list
  requires. This is the main reason linked lists exist conceptually, even
  though you'll almost never reach for one over a Python list in practice.
- You can't "slice" a linked list for free the way `nums[1:]` works (and
  is still O(n)) — you have to traverse and rebuild.

## 2. The dummy head/sentinel trick

A huge source of bugs in linked list problems: handling edge cases where
you need to modify what the *head* of the list is (e.g. removing the
first node). The standard fix is a **dummy node** that sits before the
real head:

```python
dummy = ListNode(next=head)
# ... do your logic using dummy.next instead of head directly ...
return dummy.next
```

This means "the thing before the head" always exists, so you never need
a special case for "what if I'm deleting/inserting at the very front."

## 3. Two-pointer patterns on linked lists

Same two-pointer ideas from Unit 2, adapted to a structure you can only
walk forward through (no indexing backward):

- **Slow/fast pointers (Floyd's cycle detection):** one pointer moves one
  step at a time, another moves two steps at a time. If there's a cycle,
  the fast pointer will eventually lap the slow one and they'll meet. If
  there's no cycle, the fast pointer reaches `None` first. This also
  finds "the middle of the list" in one pass — when `fast` reaches the
  end, `slow` is at the midpoint.
- **Finding the kth-from-the-end in one pass:** advance one pointer `k`
  steps ahead first, then move both pointers together until the lead
  pointer hits the end — the trailing pointer is now exactly k from the
  end. Avoids a separate pass to count the list's length first.

## 4. Reversing a linked list — the classic drill

Iterative, O(n) time, O(1) space — memorize this shape, it comes up
constantly as a subroutine in harder linked-list problems:

```python
def reverse(head):
    prev = None
    curr = head
    while curr:
        next_node = curr.next   # save before overwriting
        curr.next = prev        # reverse the pointer
        prev = curr
        curr = next_node
    return prev   # new head
```

The order matters: you must save `curr.next` *before* overwriting it,
or you lose your way forward through the original list entirely.

## 5. Recursion vs. iteration here

Linked lists are one of the few places recursion is genuinely natural —
"the rest of the list" is itself a smaller linked list, so problems like
reversal, merging, or printing can be expressed recursively too. But
remember Unit 5's lesson: recursion costs O(n) call-stack space for a
list of length n, where the iterative version is O(1) space. Know both,
default to iterative when space matters (which it usually does for long
lists, given Python's recursion limit).
