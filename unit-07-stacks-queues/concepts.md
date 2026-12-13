# Unit 7 — Stacks & Queues

## 1. Stack: LIFO (last in, first out)

A stack supports two core operations, both O(1):
- **push** — add to the top
- **pop** — remove from the top

In Python, just use a plain `list` as a stack — `append()` is push,
`pop()` (no argument) is pop, both O(1) amortized. There's no dedicated
"Stack" builtin because the list already does the job.

```python
stack = []
stack.append(1)   # push
stack.append(2)
stack.pop()        # -> 2 (pop)
```

**What stacks are actually for:** anything with a "most recent unmatched
thing" shape — matching parentheses/brackets, undo history, tracking
nested scopes, DFS (explicitly, instead of recursion's implicit call
stack — recursion *is* a stack under the hood, which is why "convert
recursion to iteration" almost always means "use an explicit stack").

## 2. Queue: FIFO (first in, first out)

A queue supports:
- **enqueue** — add to the back
- **dequeue** — remove from the front

**Do NOT use a plain Python `list` for this.** `list.pop(0)` (removing
from the front) is O(n) — it has to shift every remaining element down
one slot. If you queue/dequeue n times, that's O(n²) total, not O(n).

Use `collections.deque` instead — a doubly-linked list under the hood,
giving O(1) on **both ends**:

```python
from collections import deque
q = deque()
q.append(1)        # enqueue (add right)
q.append(2)
q.popleft()         # -> 1, dequeue (remove left), O(1)
```

`deque` is also the right tool whenever you need O(1) push/pop from
*either* end (e.g. a sliding window of recent elements) — not just for
strict FIFO queues.

**What queues are actually for:** anything with a "process in the order
it arrived" shape — BFS (level-by-level traversal), task scheduling,
sliding-window problems where you need both ends.

## 3. Monotonic stacks — the pattern that unlocks hard problems

A **monotonic stack** keeps its elements in sorted order (increasing or
decreasing) by popping off anything that breaks the order *before*
pushing the new element. This sounds abstract, so here's the shape it
solves:

> "For each element, find the next/previous element that is
> greater/smaller than it" — in O(n) total, not the naive O(n²) of
> checking every pair.

Example: **next greater element**. Walk left to right, maintain a stack
of indices whose "next greater" we haven't found yet. For each new
element, pop everything off the stack that's *smaller* than the current
element (because we just found their answer — the current element is
it), then push the current index.

```python
def next_greater(nums):
    result = [-1] * len(nums)
    stack = []  # indices, values at these indices are in decreasing order
    for i, num in enumerate(nums):
        while stack and nums[stack[-1]] < num:
            result[stack.pop()] = num
        stack.append(i)
    return result
```

Why is this O(n) total, not O(n²), even though there's a `while` loop
inside a `for` loop? Because every index gets pushed exactly once and
popped at most once — the total number of pop operations across the
*entire* run is bounded by n, not n per outer iteration. This "amortized
O(1) per element" argument comes up constantly — get comfortable with it.

## 4. Queue-based BFS preview

You won't do full graph BFS until Level 3, but the core mechanic is a
queue, so it's worth previewing: BFS explores level-by-level by
enqueuing all neighbors of the current node before moving to the next
one, guaranteeing you visit things in order of distance from the start.
Contrast with DFS (stack-based, or recursive), which dives deep before
backing out. We'll build on this directly in Level 3 — for now, just
know *why* queues are the BFS data structure and stacks are the DFS one.
