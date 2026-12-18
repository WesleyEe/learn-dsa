"""
Problem 1: Build & Traverse

Implement:
    build_tree(values)  -> builds a binary tree from a level-order list
                            where `None` marks a missing child, and
                            returns the root (or None for an empty list).
    inorder(root)        -> list of values, left-node-right
    preorder(root)        -> list of values, node-left-right
    postorder(root)       -> list of values, left-right-node

Example:
    values = [1, 2, 3, None, 4, 5, 6]
    tree:
              1
            /   \
           2     3
            \   / \
             4 5   6

    inorder(root)   -> [2, 4, 1, 5, 3, 6]
    preorder(root)  -> [1, 2, 4, 3, 5, 6]
    postorder(root) -> [4, 2, 5, 6, 3, 1]

Your task:
    1. `build_tree` reads `values` breadth-first: the first value is the
       root; then, level by level, each non-None node in the previous
       level consumes the next TWO values off the list as its left and
       right children (a `None` in the list means that position has no
       node, and contributes no children of its own to consume from).
       Using a queue (concepts.md section 4) of "nodes still waiting for
       children" makes this manageable.
    2. `inorder`/`preorder`/`postorder` are the three DFS orders from
       concepts.md section 3 — implement all three recursively.
    3. State final time and space complexity for each function in a
       comment (space should account for the recursion call stack where
       relevant).
"""

from collections import deque

from tree_node import TreeNode


def build_tree(values: list) -> TreeNode | None:
    pass


def inorder(root: TreeNode | None) -> list:
    pass


def preorder(root: TreeNode | None) -> list:
    pass


def postorder(root: TreeNode | None) -> list:
    pass


if __name__ == "__main__":
    root = build_tree([1, 2, 3, None, 4, 5, 6])
    assert inorder(root) == [2, 4, 1, 5, 3, 6]
    assert preorder(root) == [1, 2, 4, 3, 5, 6]
    assert postorder(root) == [4, 2, 5, 6, 3, 1]

    assert build_tree([]) is None
    single = build_tree([1])
    assert inorder(single) == [1]
    assert preorder(single) == [1]
    assert postorder(single) == [1]

    left_only = build_tree([1, 2, None])
    assert inorder(left_only) == [2, 1]

    print("All sample tests passed.")
