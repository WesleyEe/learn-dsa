# Progress Tracker

**Current level:** Level 1 units complete, Level 1 checkpoint pending — Level 2 in progress
**Current unit:** Unit 8 — Trees & BSTs

## Level 0 — Foundations
- [x] Big-O & complexity analysis (taught in Unit 1 concepts.md)

## Level 1 — Simple screening assessments
- [x] Unit 1 — Complexity, Arrays & Strings
- [x] Unit 2 — Two Pointers & Sliding Window
- [x] Unit 3 — Hash Maps & Sets
- [x] Unit 4 — Sorting & Binary Search
- [x] Unit 5 — Basic Recursion
- [ ] **Level 1 review checkpoint** (issued 2026-12-10, answers pending)

## Level 2 — Good local company assessments
- [x] Unit 6 — Linked Lists (review checkpoint skipped by request)
- [x] Unit 7 — Stacks & Queues (review checkpoint skipped by request)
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

- **2026-12-10 — Unit 5 complete.** All 5 problems fuzz-verified
  (factorial, fibonacci naive-vs-memoized, recursive string reversal,
  fast exponentiation, merge sort). Recurring theme this unit:
  **complexity-comment errors specifically around call-stack space**,
  distinct from Unit 1's pattern of hidden time-cost bugs — wrote O(n^2)
  space for both fibonacci versions (actual: O(n), since recursive calls
  don't stack simultaneously the way total-call-count might suggest) and
  O(n log n) space for the naive string-reversal (actual: O(n^2), since
  each of n stack frames holds a slice of decreasing size, summing to
  n^2 — same hidden-slicing-cost lesson as Unit 1 but compounded by
  recursion depth). Correctly self-caught that nothing in these problems
  technically prevents trivially calling the Python builtin
  (`x ** n`, `sorted()`) instead of implementing the algorithm — good
  critical awareness that these constraints are self-imposed exercises,
  not enforced ones, same as real take-home assessments. Two real bugs
  in merge sort: using `or` instead of `and` in the two-pointer merge
  loop condition (caused IndexError once one list was exhausted but the
  loop kept running because of the other list), and `append` instead of
  `extend` when flushing a leftover slice (silently nested a sublist
  inside the result, surfacing later as a confusing
  `TypeError: '<=' not supported between instances of 'int' and 'list'`
  once that corrupted list got used as an input to a later merge step
  one level up the recursion) — both self-fixed correctly after tracing.
  **Open items carried forward, now THREE unresolved:** (1) Unit 3's
  check-before-insert ordering question, (2) Unit 4's binary-search
  bending checkpoint, (3) Unit 5 = Level 1 checkpoint itself. Issued a
  combined Level 1 review checkpoint on 2026-12-10 covering all three
  plus a pattern-recognition question across two pointers/sliding
  window/binary search/recursion — answers pending. Do not certify
  Level 1 until this checkpoint is actually graded, even though Level 2
  (Unit 6 — Linked Lists) has already been scaffolded at the user's
  request to keep moving in parallel.

- **2026-12-12 — Unit 6 complete (review checkpoint skipped by
  request).** All 5 problems fuzz-verified (build/traverse, reverse
  iterative + recursive, cycle detection, merge two sorted lists, remove
  nth from end). Recurring bug theme this unit: **failing to actually
  wire up the `.next` link a return value depends on**, not pointer-math
  errors — Problem 2's recursive reversal had its base case return the
  new head without first setting `head.next = prev` (silently truncated
  the result to one node), and Problem 5 wrote `back = ListNode` (the
  class itself, no `()`) instead of a real dummy instance, which
  monkey-patched a class attribute onto `ListNode` and only produced
  correct output by accident (confirmed via fuzz test showing the
  leftover polluted class attribute after a run). Also caught and
  self-fixed two earlier bugs in the recursive reversal: a stray `while`
  loop mixed into the recursion caused actual infinite recursion/hang,
  and the recursive call's return value being discarded instead of
  propagated up. Problems 1, 3, 4 were clean on first submission bar
  one complexity-comment fix (Problem 1's `build_linked_list` claimed
  O(1) space while allocating n nodes — should be O(n); same category of
  space-complexity error that recurred repeatedly in Unit 5).
  **Open items unchanged, still THREE unresolved + now Unit 6's skipped
  checkpoint as a fourth:** Level 1 checkpoint (issued 2026-12-10) is
  still unanswered — do not certify Level 1 until it's graded. Unit 6's
  review checkpoint was skipped at the user's request to move straight
  to Unit 7, same as Unit 4's skip — consider bundling a Unit 6 checkpoint
  into the eventual Level 2 review checkpoint if it never gets issued
  standalone.

- **2026-12-18 — Unit 7 complete (review checkpoint skipped by
  request).** All 5 problems fuzz-verified (valid parentheses, min
  stack, daily temperatures, queue via two stacks, sliding window
  maximum). Two real bugs this unit: Problem 3 initialized its result
  array with `-1` instead of `0` for "no warmer day found," patched
  narrowly for only the last index instead of fixed at the source — any
  non-last day with no future warmer day (e.g. the hottest day
  mid-array) stayed wrong; fixed by defaulting to 0 and deleting the
  special-cased last-index patch. Problem 5's first submission stored
  *values* in the monotonic deque instead of *indices* (diverging from
  the hint), which broke on duplicate values — both window-eviction
  ("has the front fallen out of range") and "evict the exact element
  that left" are unanswerable from a value alone once duplicates exist;
  fuzz-tested this and got 1396/5000 failures, rewrote with indices at
  the user's explicit request to fix it myself (not the usual
  explain-and-let-them-fix pattern) given they asked directly — also
  caught and fixed a secondary latent bug in the same function where
  smaller values were silently dropped during initial window build
  instead of being popped-and-kept-eligible, losing values that could
  become the max of a later window. Problems 1, 2, 4 were clean
  (`ListNode`-style shared `list_node.py` pattern carried over as
  `MyQueue`'s two-stack design; `MinStack` correctly handled duplicate
  minimums via `<=` rather than `<`). Also caught my own authoring typo
  in 04's docstring (`self.in = []`, `in` is a reserved keyword) when
  the user asked for hints before writing code — good catch prompted by
  the user's own question, not something I verified proactively first.
  **Open items unchanged, now FIVE unresolved:** Level 1 checkpoint
  (2026-12-10, still unanswered, blocks Level 1 certification), plus
  skipped review checkpoints for Units 4, 6, and 7. Scaffolded Unit 8
  (Trees & BSTs) immediately at the user's request to keep moving
  without reviewing Unit 7's checkpoint first.
