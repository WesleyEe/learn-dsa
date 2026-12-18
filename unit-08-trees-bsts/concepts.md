# Unit 8 — Trees & Binary Search Trees

## 1. What a binary tree is

A binary tree is a node structure where each node has up to two
children, `left` and `right` (as opposed to a linked list's single
`.next`):

```python
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right
```

Vocabulary you'll see constantly: **root** (the top node), **leaf** (a
node with no children), **depth/level** (distance from the root),
**height** (longest path from a node down to a leaf), **subtree** (any
node plus everything below it — this is the key to thinking
recursively: a tree's left child is itself the root of a smaller tree).

## 2. Recursion is the natural shape here — more so than linked lists

Every tree problem has the same skeleton: handle the base case (usually
`if node is None: return <something>`), then combine the results of
recursing on `node.left` and `node.right`. This works because a
subtree *is* a tree — the recursive case isn't a trick, it's just the
definition of the structure applied one level down.

```python
def example(node):
    if node is None:
        return <base case value>
    left_result = example(node.left)
    right_result = example(node.right)
    return <combine left_result, right_result, node.val somehow>
```

Nearly every tree problem (max depth, counting nodes, checking balance,
summing values) is a variation of filling in those three blanks.

## 3. The three DFS traversal orders

These differ only in WHEN you visit the current node relative to
recursing into its children:

```python
def inorder(node):    # left, node, right
    if node is None: return []
    return inorder(node.left) + [node.val] + inorder(node.right)

def preorder(node):   # node, left, right
    if node is None: return []
    return [node.val] + preorder(node.left) + preorder(node.right)

def postorder(node):  # left, right, node
    if node is None: return []
    return postorder(node.left) + postorder(node.right) + [node.val]
```

**Why inorder matters specially for a BST:** visiting left-node-right on
a valid BST visits values in strictly ascending sorted order. This is
the single most useful fact about BSTs — "is this tree a valid BST" and
"find the kth smallest element" both reduce to "do an inorder traversal
and check/index into it."

(These examples build new lists for clarity — in practice you'd often
pass an accumulator list down through the calls instead, to avoid the
O(n) cost of list concatenation at every level. Worth noticing, not
required to fix unless asked.)

## 4. BFS: level-order traversal

DFS (the three orders above) dives all the way down one branch before
backing out. **BFS** instead visits the tree level by level, left to
right — and this is where Unit 7's queue comes back: you enqueue a
node's children as you visit it, so by the time you've dequeued
everything at depth d, everything at depth d+1 is already waiting in
the queue in the right order.

```python
from collections import deque

def level_order(root):
    if root is None:
        return []
    result = []
    queue = deque([root])
    while queue:
        level_size = len(queue)
        level_values = []
        for _ in range(level_size):
            node = queue.popleft()
            level_values.append(node.val)
            if node.left:
                queue.append(node.left)
            if node.right:
                queue.append(node.right)
        result.append(level_values)
    return result
```

The `level_size = len(queue)` snapshot at the top of each `while`
iteration is the trick that lets you group nodes by level — without it
you'd get one flat list, not a list of levels.

## 5. The BST invariant — and the classic mistake

A **binary search tree** requires, for every node: everything in its
left subtree is smaller, everything in its right subtree is bigger.

The classic bug: checking only `node.left.val < node.val < node.right.val`
one level at a time. This misses violations further down — a node deep
in the left subtree could still be *larger* than an ancestor two levels
up, even though it satisfies the immediate parent-child check. The
correct approach carries a valid `(low, high)` range DOWN through the
recursion, narrowing it as you go:

```python
def is_valid_bst(node, low=float('-inf'), high=float('inf')):
    if node is None:
        return True
    if not (low < node.val < high):
        return False
    return (is_valid_bst(node.left, low, node.val) and
            is_valid_bst(node.right, node.val, high))
```

Every node must fit within the range established by *all* its
ancestors, not just its immediate parent — that's why the bound gets
passed down and tightened, rather than only compared locally.

## 6. BST search/insert exploit the ordering — O(log n) IF balanced

Because of the ordering invariant, searching a BST means: compare to
the current node, go left if smaller, right if bigger, repeat — no need
to check both subtrees. This gives O(h) time where h is the tree's
height. For a balanced tree, h = O(log n). But nothing *guarantees*
balance — a BST built by inserting already-sorted data degenerates into
a straight line (effectively a linked list), making h = O(n). Keep this
caveat in mind; self-balancing trees (AVL, red-black) exist specifically
to prevent this, but implementing one is out of scope here — just know
the O(log n) claim for BST operations has a hidden assumption.
