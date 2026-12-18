"""
Problem 5: Binary Tree Level Order Traversal

Given the root of a binary tree, return its node values grouped by
level (a list of lists), visiting left to right at each level.

Example:
    tree:
              3
            /   \
           9    20
               /    \
              15     7
    level_order(root) -> [[3], [9, 20], [15, 7]]

Your task:
    1. Use BFS with a queue (concepts.md section 4), NOT recursion —
       this is the one traversal pattern that's naturally iterative,
       since you need the queue to control left-to-right, level-by-
       level order.
    2. The key trick is snapshotting `len(queue)` at the START of each
       level's processing, before you enqueue that level's children —
       otherwise you can't tell where one level ends and the next
       begins.
    3. State final time and space complexity in a comment.
"""

from collections import deque

from tree_node import TreeNode


def level_order(root: TreeNode | None) -> list:
    pass


if __name__ == "__main__":
    root = TreeNode(3, TreeNode(9), TreeNode(20, TreeNode(15), TreeNode(7)))
    assert level_order(root) == [[3], [9, 20], [15, 7]]
    assert level_order(None) == []
    assert level_order(TreeNode(1)) == [[1]]
    assert level_order(TreeNode(1, TreeNode(2), TreeNode(3))) == [[1], [2, 3]]
    print("All sample tests passed.")
