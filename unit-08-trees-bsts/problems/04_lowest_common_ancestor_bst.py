"""
Problem 4: Lowest Common Ancestor of a BST

Given the root of a BST and two values `p` and `q` that both exist in
the tree, find their lowest common ancestor (LCA) — the deepest node
that has both p and q as descendants (a node can be a descendant of
itself).

Example:
    tree:
              6
            /   \
           2     8
          / \   / \
         0   4 7   9
            / \
           3   5
    lca(root, 2, 8) -> 6   (2 and 8 only share the root as an ancestor)
    lca(root, 2, 4) -> 2   (2 is an ancestor of 4, and of itself)
    lca(root, 3, 5) -> 4

Your task:
    1. This problem is specifically about the BST, not a generic binary
       tree — exploit the ordering invariant (concepts.md section 6)
       instead of doing a generic "search both subtrees" tree traversal.
       Think about what it means, value-wise, if p and q are BOTH less
       than the current node, BOTH greater, or split across it.
    2. This can be done in O(h) time without visiting most of the tree
       — no need to search both subtrees at every node.
    3. State final time and space complexity in a comment (and compare:
       what would the complexity be if this were a generic binary tree
       instead of a BST, where you can't use value comparisons to
       decide which way to go?).
"""

from tree_node import TreeNode


def lowest_common_ancestor(root: TreeNode, p: int, q: int) -> TreeNode:
    pass


if __name__ == "__main__":
    n0 = TreeNode(0)
    n3 = TreeNode(3)
    n5 = TreeNode(5)
    n4 = TreeNode(4, n3, n5)
    n2 = TreeNode(2, n0, n4)
    n7 = TreeNode(7)
    n9 = TreeNode(9)
    n8 = TreeNode(8, n7, n9)
    root = TreeNode(6, n2, n8)

    assert lowest_common_ancestor(root, 2, 8).val == 6
    assert lowest_common_ancestor(root, 2, 4).val == 2
    assert lowest_common_ancestor(root, 3, 5).val == 4
    assert lowest_common_ancestor(root, 0, 5).val == 2
    assert lowest_common_ancestor(root, 7, 9).val == 8
    print("All sample tests passed.")
