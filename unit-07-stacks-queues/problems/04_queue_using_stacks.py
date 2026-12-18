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


# Time complexity of O(1) amortized for each operation, and space complexity of O(n)
class MyQueue:
    def __init__(self):
        self.in_stack = []
        self.out_stack = []

    def push(self, x: int) -> None:
        self.in_stack.append(x)

    def pop(self) -> int:
        if len(self.out_stack) != 0:
            return self.out_stack.pop()
        else:
            while len(self.in_stack) != 0:
                popped_num = self.in_stack.pop()
                self.out_stack.append(popped_num)
            return self.out_stack.pop()

    def peek(self) -> int:
        if len(self.out_stack) != 0:
            return self.out_stack[-1]
        else:
            while len(self.in_stack) != 0:
                popped_num = self.in_stack.pop()
                self.out_stack.append(popped_num)
            return self.out_stack[-1]

    def empty(self) -> bool:
        if len(self.in_stack) == 0 and len(self.out_stack) == 0:
            return True
        return False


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
