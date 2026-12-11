# Level 1 Review Checkpoint

Covers Units 1-5 (Complexity/Arrays/Strings, Two Pointers & Sliding
Window, Hash Maps & Sets, Sorting & Binary Search, Basic Recursion).
Reasoning-only — no code required, just write your answers in the spaces
below. Tell me "review level 1 checkpoint" when you've filled it in.

---

## Q1 — revisiting Unit 3's unanswered question

Given a list with duplicates, you're using a hashmap/set to find two
indices whose values sum to a target — same pattern as Two Sum, but now
duplicates matter (e.g. `[3, 3]`, target `6`, should find that pair).
For each element, do you check the dict for the complement *before* or
*after* inserting the current element? State which, and say what goes
wrong with the other order.

**Your answer:**


---

## Q2 — binary search, bending the template

Given an array where `nums[i] != nums[i+1]` for all adjacent pairs (no
two neighbors are equal) and it's guaranteed to contain at least one
"peak" (an element greater than both neighbors, with array edges treated
as `-infinity`), describe how you'd find the index of *any* peak in
**O(log n)** using binary search — even though the array isn't sorted at
all. (Hint: at any `mid`, compare `nums[mid]` to `nums[mid+1]` — which
direction does that comparison guarantee a peak exists?)

**Your answer:**


---

## Q3 — recursion, call-stack reasoning

Suppose someone writes `is_palindrome_recursive(s)` that recurses one
character pair inward at a time (checking `s[0] == s[-1]`, then
recursing on `s[1:-1]`), for a string of length 10,000. Two issues to
reason through:
  (a) what's the actual time AND space complexity, given what you now
      know about slicing costs inside recursion (Unit 5, Problem 3's
      lesson)?
  (b) Python's default recursion limit is ~1000; would this crash, and
      if so, with what?

**Your answer:**


---

## Q4 — pattern recognition, mixed

For each of these, name which *technique* (not full solution) you'd
reach for first, and why:
  (a) "find the length of the longest substring with at most 2 distinct
      characters"
  (b) "given a sorted array, find the smallest element >= a target"
  (c) "compute the nth term of a sequence defined as
      `f(n) = f(n-1) + f(n-2) + f(n-3)`"

**Your answer:**

