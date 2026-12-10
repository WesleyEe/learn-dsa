"""
Problem 2: Fibonacci

Given a non-negative integer `n`, return the nth Fibonacci number, where
fib(0) = 0, fib(1) = 1, and fib(n) = fib(n-1) + fib(n-2) for n >= 2.

Example:
    fibonacci(0) -> 0
    fibonacci(1) -> 1
    fibonacci(6) -> 8   # 0,1,1,2,3,5,8

Constraints:
    - 0 <= n <= 30

Your task:
    1. Write the naive recursive version first (direct translation of the
       definition above). Run it and time it mentally for n=30 — notice
       it's slow. State why in a comment: what's the actual time
       complexity, and why ("overlapping subproblems" — see concepts.md
       section 3)?
    2. Now write a memoized version — cache each fib(k) the first time
       it's computed (a dict keyed by n, or `functools.lru_cache`), so
       repeated calls with the same n are O(1) lookups.
    3. State final time and space complexity for your memoized version in
       a comment.
"""

from functools import lru_cache


# Time complexity is O(2^n) and space complexity is O(n)
def fibonacci_naive(n: int) -> int:

    if n == 0:
        return 0
    elif n == 1:
        return 1

    return fibonacci_naive(n - 1) + fibonacci_naive(n - 2)


# Time complexity is O(n) and space complexity is O(n)
@lru_cache(maxsize=None)
def fibonacci_memo(n: int) -> int:

    if n == 0:
        return 0
    elif n == 1:
        return 1

    return fibonacci_memo(n - 1) + fibonacci_memo(n - 2)


if __name__ == "__main__":
    for fib in (fibonacci_naive, fibonacci_memo):
        assert fib(0) == 0
        assert fib(1) == 1
        assert fib(6) == 8
        assert fib(10) == 55
    print("All sample tests passed.")
