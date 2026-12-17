# Balanced Parentheses using Stack
def is_balanced(expression):
    stack = []
    pairs = {
        ')': '(',
        '}': '{',
        ']': '['
    }
    for ch in expression:
        if ch in "({[":
            stack.append(ch)
        elif ch in ")}]":
            if not stack:
                return False
            if stack.pop() != pairs[ch]:
                return False
    return len(stack) == 0
expression = input("Enter expression: ")
if is_balanced(expression):
    print("Balanced Parentheses")
else:
    print("Not Balanced")
