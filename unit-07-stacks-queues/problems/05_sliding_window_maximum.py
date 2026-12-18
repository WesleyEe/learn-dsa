"""
Problem 5: Sliding Window Maximum

Given a list of integers `nums` and a window size `k`, return a list of
the maximum value in each sliding window of size k as it moves from the
left of the array to the right.

Example:
    nums = [1, 3, -1, -3, 5, 3, 6, 7], k = 3
    windows: [1,3,-1] [3,-1,-3] [-1,-3,5] [-3,5,3] [5,3,6] [3,6,7]
    maxes:      3          3          5         5       6       7
    result: [3, 3, 5, 5, 6, 7]

Your task:
    1. The naive approach (scan each window of size k for its max) is
       O(n*k). Use a MONOTONIC DEQUE to do it in O(n) total:
       - Store INDICES in a deque, kept in decreasing order of value.
       - Before adding a new index, pop off indices from the back whose
         value is smaller than the current value (they can never be the
         max of any future window once a bigger number is in play).
       - Pop off indices from the FRONT if they've fallen out of the
         current window (index <= current_index - k).
       - The front of the deque is always the max of the current window.
    2. This needs BOTH ends of the deque — this is exactly why
       concepts.md says deque isn't just "for queues," it's for anything
       needing O(1) push/pop on either side.
    3. State final time and space complexity in a comment.
"""

from collections import deque


# Time complexity of O(n) and space complexity of O(n)
def max_sliding_window(nums: list, k: int) -> list:
    result = []
    max_deque = deque()  # indices, values at these indices are decreasing

    for i, num in enumerate(nums):
        while max_deque and nums[max_deque[-1]] < num:
            max_deque.pop()
        max_deque.append(i)

        if max_deque[0] <= i - k:
            max_deque.popleft()

        if i >= k - 1:
            result.append(nums[max_deque[0]])

    return result


if __name__ == "__main__":
    assert max_sliding_window([1, 3, -1, -3, 5, 3, 6, 7], 3) == [3, 3, 5, 5, 6, 7]
    assert max_sliding_window([1], 1) == [1]
    assert max_sliding_window([9, 11], 2) == [11]
    assert max_sliding_window([4, -2], 2) == [4]
    assert max_sliding_window([1, 2, 3, 4, 5], 1) == [1, 2, 3, 4, 5]
    assert max_sliding_window([5, 4, 3, 2, 1], 5) == [5]
    print("All sample tests passed.")
