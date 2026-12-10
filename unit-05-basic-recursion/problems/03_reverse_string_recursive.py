"""
Problem 3: Reverse a String Recursively

Given a string `s`, return it reversed. You must use recursion (no
loops, no slicing with [::-1], no built-in reverse) — the point is
practicing how to express an iterative-feeling problem recursively.

Example:
    reverse_string("hello") -> "olleh"
    reverse_string("") -> ""
    reverse_string("a") -> "a"

Constraints:
    - 0 <= len(s) <= 1000 (kept small so recursion depth isn't an issue)

Your task:
    1. Base case: what's the simplest string you can reverse "for free"?
    2. Recursive case: how can you express reverse(s) in terms of
       reverse(some smaller slice of s), plus one character placed in the
       right spot?
    3. State final time and space complexity in a comment. (Careful: if
       you build up a new string by concatenation at each level, string
       concatenation itself has a cost — think about what that does to
       your true time complexity across all the recursive calls.)
"""


# Time complexity is O(n^2) and space complextiy is O(n^2)
def reverse_string(s: str) -> str:

    if len(s) == 0:
        return ""

    return s[-1] + reverse_string(s[:-1])


## Better O(n) time and O(n) space complexity solution
# def reverse_string(s: str) -> str:
#     chars = list(s)

#     def helper(lo: int, hi: int) -> None:
#         if lo >= hi:
#             return
#         chars[lo], chars[hi] = chars[hi], chars[lo]
#         helper(lo + 1, hi - 1)

#     helper(0, len(chars) - 1)
#     return "".join(chars)


if __name__ == "__main__":
    assert reverse_string("hello") == "olleh"
    assert reverse_string("") == ""
    assert reverse_string("a") == "a"
    assert reverse_string("ab") == "ba"
    assert reverse_string("racecar") == "racecar"
    print("All sample tests passed.")
