"""
Problem 2: Min Stack

Design a stack that supports push, pop, top, and retrieving the minimum
element, ALL in O(1) time.

    push(val)  -> push val onto the stack
    pop()      -> remove the element on top of the stack
    top()      -> get the top element
    get_min()  -> retrieve the minimum element in the stack

Example:
    stack = MinStack()
    stack.push(-2)
    stack.push(0)
    stack.push(-3)
    stack.get_min()  # -> -3
    stack.pop()
    stack.top()      # -> 0
    stack.get_min()  # -> -2

Your task:
    1. The naive approach (scan the whole stack for the min each time
       get_min() is called) is O(n), not O(1). Think about how to track
       the running minimum incrementally as you push/pop, WITHOUT
       breaking get_min() when you pop the current minimum off.
       Hint: a second stack, tracking "the min at this point in time."
    2. Handle the case where you push a value equal to the current min.
    3. State final time and space complexity (per operation, and overall
       space) in a comment.
"""


class MinStack:
    def __init__(self):
        pass

    def push(self, val: int) -> None:
        pass

    def pop(self) -> None:
        pass

    def top(self) -> int:
        pass

    def get_min(self) -> int:
        pass


if __name__ == "__main__":
    stack = MinStack()
    stack.push(-2)
    stack.push(0)
    stack.push(-3)
    assert stack.get_min() == -3
    stack.pop()
    assert stack.top() == 0
    assert stack.get_min() == -2

    stack2 = MinStack()
    stack2.push(5)
    stack2.push(5)
    stack2.push(5)
    assert stack2.get_min() == 5
    stack2.pop()
    assert stack2.get_min() == 5
    stack2.pop()
    assert stack2.get_min() == 5

    print("All sample tests passed.")
