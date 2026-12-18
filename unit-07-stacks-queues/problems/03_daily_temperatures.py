"""
Problem 3: Daily Temperatures

Given a list of daily temperatures, return a list `answer` such that
`answer[i]` is the number of days you'd have to wait after day i to get
a warmer temperature. If there is no future day with a warmer
temperature, `answer[i] = 0`.

Example:
    temperatures = [73, 74, 75, 71, 69, 72, 76, 73]
    answer       = [1,  1,  4,  2,  1,  1,  0,  0]

Your task:
    1. The naive approach (for each day, scan forward until you find a
       warmer one) is O(n^2). Use a MONOTONIC STACK to do it in O(n) —
       see concepts.md section 3 for the exact pattern.
    2. Think about what you store on the stack (hint: indices, not
       temperatures — you need the index to compute the day-gap).
    3. State final time and space complexity in a comment.
"""


# Time complexity of O(n) and space complexity of O(n)
def daily_temperatures(temperatures: list) -> list:

    result = [0] * len(temperatures)
    stack = []  # indices, values at these indices are in decreasing order
    for i, temp in enumerate(temperatures):
        while stack and temperatures[stack[-1]] < temp:
            popped_idx = stack.pop()
            result[popped_idx] = i - popped_idx
        stack.append(i)
    return result


if __name__ == "__main__":
    assert daily_temperatures([73, 74, 75, 71, 69, 72, 76, 73]) == [
        1,
        1,
        4,
        2,
        1,
        1,
        0,
        0,
    ]
    assert daily_temperatures([30, 40, 50, 60]) == [1, 1, 1, 0]
    assert daily_temperatures([30, 60, 90]) == [1, 1, 0]
    assert daily_temperatures([90, 60, 30]) == [0, 0, 0]
    assert daily_temperatures([]) == []
    print("All sample tests passed.")
