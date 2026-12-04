# Progress Tracker

**Current level:** Level 1 in progress — Units 1-4 complete
**Current unit:** Unit 5 — Basic Recursion

## Level 0 — Foundations
- [x] Big-O & complexity analysis (taught in Unit 1 concepts.md)

## Level 1 — Simple screening assessments
- [x] Unit 1 — Complexity, Arrays & Strings
- [x] Unit 2 — Two Pointers & Sliding Window
- [x] Unit 3 — Hash Maps & Sets
- [x] Unit 4 — Sorting & Binary Search
- [ ] Unit 5 — Basic Recursion
- [ ] **Level 1 review checkpoint**

## Level 2 — Good local company assessments
- [ ] Unit 6 — Linked Lists
- [ ] Unit 7 — Stacks & Queues
- [ ] Unit 8 — Trees & BSTs
- [ ] Unit 9 — Recursion & Backtracking
- [ ] Unit 10 — Sorting Algorithms Deep Dive
- [ ] **Level 2 review checkpoint**

## Level 3 — MNC / mid-tier level
- [ ] Unit 11 — Heaps & Priority Queues
- [ ] Unit 12 — Graphs I (BFS/DFS, Topo Sort)
- [ ] Unit 13 — Union-Find
- [ ] Unit 14 — Dynamic Programming I (1D & 2D)
- [ ] Unit 15 — Tries
- [ ] Unit 16 — Intervals & Greedy
- [ ] Unit 17 — Bit Manipulation
- [ ] **Level 3 review checkpoint**

## Level 4 — FAANG / Meta screening-ready
- [ ] Unit 18 — Advanced DP
- [ ] Unit 19 — Graphs II (Dijkstra, MST)
- [ ] Unit 20 — Advanced Backtracking & Combinatorics
- [ ] Unit 21 — Design Problems (LRU Cache, Iterators, etc.)
- [ ] Unit 22 — String Algorithms (KMP, Rolling Hash)
- [ ] **Level 4 review checkpoint**

## Level 5 — Meta onsite polish
- [ ] Timed mixed mock interviews
- [ ] Verbal-explanation practice
- [ ] **Final certification**

---
*Log notes (dates, weak spots, things to revisit) go below as we go.*

- **2026-10-07 — Unit 1 complete.** All 5 problems solved and verified
  (fuzz-tested, not just sample asserts). Recurring pattern to watch:
  stated complexity not matching actual code — happened 3x (`sum()`
  inside a loop, a dead-but-harmless guard condition, and list slicing
  `nums[1:]` silently costing O(n) space). Build the reflex: check every
  line inside a loop for hidden O(n) work, and treat any `list[a:b]`
  slice as a red flag for "am I copying when I meant to iterate by
  index?" Checkpoint: set-based duplicate detection was clean; binary
  search for insert-position had a real boundary-condition gap (narrowing
  a 2-element range skipped straight past the "length 1" base case to
  empty) — re-anchor on the `lo <= hi` / return `lo` idiom rather than
  "subarray length" reasoning, and always use index pointers (`lo`,
  `hi`) instead of literal slicing for binary search.

- **2026-11-10 — Unit 2 complete.** All 5 problems + 2 checkpoint
  questions solved and fuzz-verified. Recurring bug pattern this unit:
  **state going stale inside a loop** — happened repeatedly: a value
  computed once before a loop but never recomputed after pointers moved
  (review_qn_two's `sum_of_ptr`), a length/window-size computed using a
  pointer *before* it was incremented instead of after (Problem 3's
  first draft), and outer-loop termination relying on a side-effect
  condition that doesn't fire every iteration (Problem 3's infinite
  loop, fixed by switching to `for right in range(n)` instead of a
  `while` keyed off `left`). General lesson: when a loop body recomputes
  something from pointers/indices, double-check it's recomputed in the
  same iteration those pointers changed, not reused from a stale value.
  Also hit two correctness-via-missing-case bugs in Three Sum (duplicate
  triplets from a repeated outer pivot, fixed with the standard
  skip-adjacent-duplicate idiom) — good self-debugging there, correctly
  reasoned that a hand-traced test with no duplicate values could never
  have caught a duplicate-handling bug. Pattern recognition across the
  checkpoint was solid: correctly ruled out sliding window once negative
  values were introduced and reached for prefix-sum+hashmap instead.

- **2026-11-12 — Unit 3 complete.** All 5 problems + 3 checkpoint
  questions solved and fuzz-verified. No real correctness bugs this unit
  (a first for the course) — issues were all style/precision: redundant
  `if/return True/return False` patterns collapsible to a direct return,
  a `defaultdict(int)` used where a plain `dict` sufficed, duplicated
  assignment logic across `if/else` branches collapsible to one line
  after the branch, and repeated complexity-comment imprecision (writing
  O(n) when the true bound was O(d) for distinct elements, or inventing
  an undefined variable like O(j) instead of stating the bound
  concretely). Checkpoint went well on use-case recognition (frequency
  vs. membership vs. grouping) but the check-before-insert-vs-insert-
  before-check ordering question (Q3, pair-sum with duplicates) was left
  unanswered when moving on — this exact ordering subtlety has now
  surfaced 3 times across Units 2-3 (review_qn_one, Problem 5, this
  checkpoint). Explicitly re-drill this before Level 1 checkpoint: when
  using a hashmap to find a complement/pair within one pass, always
  check membership *before* inserting the current element, so an element
  never matches against itself.

- **2026-12-04 — Unit 4 complete (review checkpoint skipped by request).**
  All 5 problems fuzz-verified, including hang-detection fuzzing for
  Problem 4 (rotated array search) given its history of infinite-loop
  risk. Recurring bug pattern this unit: **off-by-one boundary indices
  derived from `mid` instead of the array's actual half-boundaries**
  (Problem 4's original `nums[mid-1]`/`nums[mid+1]` caused both a wrong
  "which half is sorted" check and an actual IndexError crash via
  negative-index wraparound when `mid` landed at 0). Good debugging
  dialogue on *why* `hi = mid` is always safe to narrow with but
  `lo = mid` is not (floor-division bias: `mid` can equal `lo` but is
  always strictly less than `hi` when `lo < hi`) — ended up simplifying
  to a fully consistent `mid-1`/`mid+1` pattern on every narrowing step,
  never keeping `mid` in the window anywhere, which is both correct and
  easier to reason about than the mixed version. No bugs in Problems
  1-3, 5 — binary search template, insert-position variant, first/last
  position (dual biased search), and kth-largest via `heapq.nlargest`
  were all clean on first or near-first submission.
  **Open item:** Unit 4 review checkpoint was skipped at the user's
  request to move straight to Unit 5 — revisit mixed binary-search
  bending questions before certifying Level 1, and note the
  check-before-insert ordering issue from Unit 3 is still unverified as
  resolved (never got a direct answer to that checkpoint question
  either).
