"""
Problem 3: Validate Binary Search Tree

Given the root of a binary tree, determine if it is a valid binary
search tree (BST): for every node, ALL values in its left subtree are
strictly less than the node's value, and ALL values in its right
subtree are strictly greater — not just its immediate children.

Example:
    tree:
          5
        /   \
       1     4
            /   \
           3     6
    is_valid_bst(root) -> False
    (node 4 is in 5's right subtree, so EVERYTHING under it must be > 5.
     Node 3 satisfies the local check "3 < 4" against its immediate
     parent, but 3 is not > 5, so the tree is invalid overall.)

Your task:
    1. This is the classic trap from concepts.md section 5: checking
       only `left.val < node.val < right.val` one level at a time is
       NOT enough. Use the (low, high) range-passing approach instead.
    2. Think about what range the root starts with, and how the range
       narrows as you recurse left vs. right.
    3. State final time and space complexity in a comment.
"""

from tree_node import TreeNode


def is_valid_bst(root: TreeNode | None) -> bool:
    pass


if __name__ == "__main__":
    valid = TreeNode(5, TreeNode(1), TreeNode(8, TreeNode(6), TreeNode(9)))
    assert is_valid_bst(valid) is True

    # classic trap case: passes a naive local check but isn't a valid BST
    trap = TreeNode(5, TreeNode(1), TreeNode(4, TreeNode(3), TreeNode(6)))
    assert is_valid_bst(trap) is False

    assert is_valid_bst(None) is True
    assert is_valid_bst(TreeNode(1)) is True
    assert is_valid_bst(TreeNode(1, TreeNode(1))) is False
    print("All sample tests passed.")
