"""
Problem 2: Maximum Depth of Binary Tree

Given the root of a binary tree, return its maximum depth (the number
of nodes along the longest path from the root down to the farthest
leaf).

Example:
    tree:
              3
            /   \
           9    20
               /    \
              15     7
    max_depth(root) -> 3

Your task:
    1. Think recursively (concepts.md section 2): what's the max depth
       of an empty tree (base case)? Given the max depth of the left
       and right subtrees, how do you combine them to get this node's
       answer?
    2. State final time and space complexity in a comment (space should
       account for the recursion call stack — think about worst case
       vs. best case tree shape).
"""

from tree_node import TreeNode


def max_depth(root: TreeNode | None) -> int:
    pass


if __name__ == "__main__":
    root = TreeNode(3, TreeNode(9), TreeNode(20, TreeNode(15), TreeNode(7)))
    assert max_depth(root) == 3
    assert max_depth(None) == 0
    assert max_depth(TreeNode(1)) == 1
    assert max_depth(TreeNode(1, TreeNode(2, TreeNode(3)))) == 3
    print("All sample tests passed.")
