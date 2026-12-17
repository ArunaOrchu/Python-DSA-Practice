# Infix to Prefix Conversion
def precedence(op):
    if op == '^':
        return 3
    elif op == '*' or op == '/':
        return 2
    elif op == '+' or op == '-':
        return 1
    return 0
def infix_to_prefix(expression):
    expression = expression[::-1]
    expression = ''.join(
        ')' if ch == '(' else
        '(' if ch == ')' else ch
        for ch in expression
    )
    stack = []
    result = []
    for ch in expression:
        if ch.isalnum():
            result.append(ch)
        elif ch == '(':
            stack.append(ch)
        elif ch == ')':
            while stack and stack[-1] != '(':
                result.append(stack.pop())
            stack.pop()
      else:
            while (stack and stack[-1] != '(' and
                   (precedence(stack[-1]) > precedence(ch) or
                    (precedence(stack[-1]) == precedence(ch) and ch == '^'))):
                result.append(stack.pop())
            stack.append(ch)
    while stack:
        result.append(stack.pop())
    return ''.join(result[::-1])
expression = input("Enter infix expression: ")
print("Prefix expression:", infix_to_prefix(expression))
