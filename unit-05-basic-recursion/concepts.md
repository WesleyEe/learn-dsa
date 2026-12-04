# Unit 5 — Basic Recursion

## 1. What recursion actually is

A recursive function is one that calls itself on a smaller version of the
same problem, until it hits a version small enough to answer directly.
Every correct recursive function needs exactly two parts:

- **Base case:** the smallest input(s) you can answer without recursing.
  Get this wrong (missing it, or getting the boundary off-by-one) and you
  get infinite recursion → `RecursionError: maximum recursion depth exceeded`.
- **Recursive case:** how to reduce the problem to a smaller version of
  itself, plus how to combine that smaller answer into the answer for the
  current input.

```python
def factorial(n):
    if n == 0:          # base case
        return 1
    return n * factorial(n - 1)   # recursive case
```

## 2. The call stack — why recursion has a real space cost

Every recursive call pushes a new stack frame (local variables, where to
resume) onto the call stack. Nothing is popped off until that call
*returns*. So a recursive function that goes `n` levels deep uses **O(n)
space on the call stack**, even if it never allocates a single list or
dict — this is easy to forget when eyeballing "space complexity" as just
"what data structures did I allocate." Python's default recursion limit is
~1000 — exceeding it crashes with `RecursionError`, which is itself a clue
you should look for either a bug (missing/wrong base case) or a problem
genuinely too deep for straightforward recursion (where you'd convert to
iteration or increase the limit, situational).

## 3. Why naive recursion can be exponential — overlapping subproblems

Compare two ways to compute Fibonacci:

```python
def fib(n):
    if n <= 1:
        return n
    return fib(n - 1) + fib(n - 2)
```

This looks like it does `O(n)` work, but it doesn't — `fib(5)` calls
`fib(4)` and `fib(3)`, `fib(4)` calls `fib(3)` and `fib(2)`... `fib(3)` gets
computed twice, `fib(2)` three times, and so on. This recomputation
compounds to **O(2^n)** time. The fix — **memoization**: cache each
`fib(k)` the first time it's computed, so every subsequent call with the
same `k` is an O(1) lookup instead of a full re-expansion. With memoization
(a dict keyed by `n`, or `functools.lru_cache`), this collapses to **O(n)**
time, O(n) space (for the cache + call stack). This is your first real
taste of dynamic programming, which gets a full unit later (Level 3) — for
now, just recognize the shape: *recursion + overlapping subproblems +
caching = huge speedup*.

## 4. Divide and conquer — recursion that splits the problem in half

A different recursive shape: instead of shrinking by 1 each call (like
factorial), shrink by *half* each call. This is how binary search's
recursive form works, and it's the shape behind merge sort and quicksort.
The key complexity insight: if you split into 2 halves of size n/2, and do
O(n) work to combine their results, the total cost follows the pattern
`T(n) = 2*T(n/2) + O(n)`, which works out to **O(n log n)** — this is the
Master Theorem territory, but you don't need the formal theorem to use the
pattern; you just need to recognize "split in half, recurse on each half,
combine" as the structure behind several classic O(n log n) algorithms.

## 5. Recursion vs. iteration — when to reach for which

Most of what you've written so far (loops, two pointers, sliding window)
is iterative. Recursion tends to be the natural fit when:
- The problem is naturally defined in terms of smaller versions of itself
  (tree/graph traversal — coming in Level 2 — is the biggest example).
- "Divide and conquer" genuinely simplifies the logic (merge sort).
- You need to explore multiple branching possibilities (backtracking —
  Level 2/3), which is awkward to write iteratively.

Anything you *can* write as a simple loop, you generally should — recursion
adds call-stack overhead and risk of hitting Python's recursion limit for
no benefit if a loop does the same job just as clearly.
