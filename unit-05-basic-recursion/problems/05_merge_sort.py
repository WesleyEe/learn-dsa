"""
Problem 5: Merge Sort

Implement merge sort: given a list of integers `nums`, return a new list
containing the same elements in ascending sorted order.

Example:
    merge_sort([5, 2, 4, 6, 1, 3]) -> [1, 2, 3, 4, 5, 6]
    merge_sort([]) -> []
    merge_sort([1]) -> [1]

Constraints:
    - 0 <= len(nums) <= 10^4
    - Must be O(n log n) — this is the classic divide-and-conquer sort,
      not an excuse to just call sorted(nums).

Your task:
    1. Base case: a list of length 0 or 1 is already sorted.
    2. Recursive case: split the list into two halves, recursively sort
       each half, then merge the two sorted halves back together with a
       two-pointer merge (you've written a two-pointer merge-like pattern
       before — Unit 2's checkpoint pair-sum problem used two converging
       pointers; this is two pointers each walking forward through a
       separate sorted list instead).
    3. Write the merge step as its own helper function — don't inline it,
       it's cleaner to reason about separately.
    4. State final time and space complexity in a comment. (concepts.md
       section 4 covers why this works out to O(n log n) — try to explain
       it in your own words in the comment, not just quote the formula.)
"""


def merge_sort_two_lists(list1, list2):

    combined = []
    idx1 = 0
    idx2 = 0

    while idx1 <= len(list1) - 1 and idx2 <= len(list2) - 1:
        if list1[idx1] <= list2[idx2]:
            combined.append(list1[idx1])
            idx1 += 1
        else:
            combined.append(list2[idx2])
            idx2 += 1

    if idx1 <= len(list1) - 1:
        combined.extend(list1[idx1:])
    elif idx2 <= len(list2) - 1:
        combined.extend(list2[idx2:])

    return combined


# Time complexity of O(n log n) and space complexity of O(n)
# Space complexity of O(n) because have to return a new list of the same length => n
# Time complexity of O(n log n) because have to break down the input list 'log n' times, followed by 'n' comparison operations for the combination


def merge_sort(nums: list[int]) -> list[int]:

    if len(nums) <= 1:
        return nums

    mid_idx = len(nums) // 2

    left_half = merge_sort(nums[:mid_idx])
    right_half = merge_sort(nums[mid_idx:])

    return merge_sort_two_lists(left_half, right_half)


if __name__ == "__main__":
    assert merge_sort([5, 2, 4, 6, 1, 3]) == [1, 2, 3, 4, 5, 6]
    assert merge_sort([]) == []
    assert merge_sort([1]) == [1]
    assert merge_sort([2, 1]) == [1, 2]
    assert merge_sort([3, 3, 1, 2, 2]) == [1, 2, 2, 3, 3]
    print("All sample tests passed.")
