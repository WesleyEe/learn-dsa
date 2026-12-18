"""
Problem 1: Valid Parentheses

Given a string containing just the characters '(', ')', '{', '}', '[',
']', determine if the input string is valid. Valid means: every opening
bracket has a matching closing bracket of the SAME type, and brackets are
closed in the correct order (properly nested).

Examples:
    "()[]{}" -> True
    "(]"      -> False
    "([)]"    -> False  (wrong order — ) closes ( before [ is closed)
    "{[]}"    -> True

Your task:
    1. Use a stack: push opening brackets, and when you see a closing
       bracket, check it matches the top of the stack.
    2. Think about what it means if the stack is empty when you see a
       closing bracket, and what it means if the stack isn't empty at
       the very end.
    3. State final time and space complexity in a comment.
"""


# Time complexity is O(n) while space complexity is O(n)
def is_valid(s: str) -> bool:

    stack = []

    for char in s:
        if char in ["(", "{", "["]:
            stack.append(char)
        else:
            if len(stack) == 0:
                return False
            popped_char = stack.pop()
            if (
                (char == ")" and popped_char != "(")
                or (char == "]" and popped_char != "[")
                or (char == "}" and popped_char != "{")
            ):
                return False

    if len(stack) != 0:
        return False

    return True


if __name__ == "__main__":
    assert is_valid("()[]{}") is True
    assert is_valid("(]") is False
    assert is_valid("([)]") is False
    assert is_valid("{[]}") is True
    assert is_valid("") is True
    assert is_valid("(") is False
    assert is_valid(")") is False
    print("All sample tests passed.")
