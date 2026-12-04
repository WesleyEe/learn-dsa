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


def fibonacci_naive(n: int) -> int:
    pass


def fibonacci_memo(n: int) -> int:
    pass


if __name__ == "__main__":
    for fib in (fibonacci_naive, fibonacci_memo):
        assert fib(0) == 0
        assert fib(1) == 1
        assert fib(6) == 8
        assert fib(10) == 55
    print("All sample tests passed.")
