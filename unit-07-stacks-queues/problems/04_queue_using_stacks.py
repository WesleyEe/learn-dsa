"""
Problem 4: Implement Queue Using Stacks

Implement a FIFO queue using only stack operations (push, pop, peek
top, check empty). You must use TWO stacks (plain Python lists, using
only append/pop(-1)/peek-last/len — no deque, no indexing into the
middle).

    push(x)  -> push element x to the back of the queue
    pop()    -> remove and return the element from the front
    peek()   -> return the element at the front without removing it
    empty()  -> return whether the queue is empty

Example:
    q = MyQueue()
    q.push(1)
    q.push(2)
    q.peek()   # -> 1
    q.pop()    # -> 1
    q.empty()  # -> False

Your task:
    1. Use two stacks: one for incoming pushes, one for outgoing
       pops/peeks. Think about WHEN you need to transfer elements from
       one to the other (hint: not on every single operation).
    2. Your pop/peek can be amortized O(1) even though a single call
       might do O(n) work — think about why the cost "spreads out" over
       many calls, same amortized argument as the monotonic stack in
       concepts.md.
    3. State the amortized time complexity per operation, and space, in
       a comment.
"""


class MyQueue:
    def __init__(self):
        pass

    def push(self, x: int) -> None:
        pass

    def pop(self) -> int:
        pass

    def peek(self) -> int:
        pass

    def empty(self) -> bool:
        pass


if __name__ == "__main__":
    q = MyQueue()
    q.push(1)
    q.push(2)
    assert q.peek() == 1
    assert q.pop() == 1
    assert q.empty() is False
    q.push(3)
    q.push(4)
    assert q.pop() == 2
    assert q.pop() == 3
    assert q.peek() == 4
    assert q.pop() == 4
    assert q.empty() is True
    print("All sample tests passed.")
