"""
Problem 4: Power Function (Fast Exponentiation)

Implement `my_pow(x, n)` which calculates x raised to the power n (x^n),
for integer n (can be negative).

Example:
    my_pow(2.0, 10) -> 1024.0
    my_pow(2.1, 3) -> 9.261
    my_pow(2.0, -2) -> 0.25

Constraints:
    - -100.0 < x < 100.0
    - -2^31 <= n <= 2^31 - 1
    - Naive approach (multiply x by itself n times) is O(n) — this problem
      specifically wants O(log n).

Your task:
    1. Naive recursion: my_pow(x, n) = x * my_pow(x, n - 1). Correct, but
       O(n) — write this first if it helps, then improve it.
    2. Fast exponentiation (divide and conquer): notice that
       x^n = (x^(n//2))^2 when n is even, and x^n = x * (x^(n//2))^2 when
       n is odd. This halves n each recursive call instead of
       decrementing by 1 — that's the O(log n) win.
    3. Handle negative n (x^-n = 1 / x^n) and n == 0 (anything^0 = 1,
       including as a base case for your recursion).
    4. State final time and space complexity in a comment.
"""


# Time complexity of O(logn) and space complexity of O(logn)
def my_pow(x: float, n: int) -> float:

    if n == 0:
        return 1
    elif n == -1:
        return 1 / x

    if n % 2 == 1:  # odd case
        return x * (my_pow(x, n // 2)) ** 2
    else:
        return my_pow(x, n // 2) ** 2


if __name__ == "__main__":
    assert abs(my_pow(2.0, 10) - 1024.0) < 1e-9
    assert abs(my_pow(2.1, 3) - 9.261) < 1e-9
    assert abs(my_pow(2.0, -2) - 0.25) < 1e-9
    assert abs(my_pow(5.0, 0) - 1.0) < 1e-9
    assert abs(my_pow(1.0, 1000) - 1.0) < 1e-9
    print("All sample tests passed.")
