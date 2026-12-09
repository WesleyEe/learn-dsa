"""
Problem 1: Factorial

Given a non-negative integer `n`, return n! (n factorial), using recursion.
0! is defined as 1.

Example:
    factorial(5) -> 120   # 5*4*3*2*1
    factorial(0) -> 1

Constraints:
    - 0 <= n <= 20 (kept small so recursion depth isn't an issue)

Your task:
    1. Identify the base case (what's the smallest input you can answer
       directly, without recursing further?).
    2. Identify the recursive case (how does factorial(n) relate to
       factorial(n - 1)?).
    3. State final time and space complexity in a comment. Remember:
       space includes the call stack, not just data structures you
       explicitly allocate.
"""


# Time complexity is O(n) and space complexity is O(n)
def factorial(n: int) -> int:
    if n <= 1:
        return 1
    return n * factorial(n - 1)


if __name__ == "__main__":
    assert factorial(0) == 1
    assert factorial(1) == 1
    assert factorial(5) == 120
    assert factorial(10) == 3628800
    print("All sample tests passed.")
