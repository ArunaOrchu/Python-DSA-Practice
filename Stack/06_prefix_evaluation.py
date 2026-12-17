# Prefix Expression Evaluation
def evaluate_prefix(expression):
    stack = []
    tokens = expression.split()
    for token in reversed(tokens):
        if token.lstrip('-').isdigit():
            stack.append(int(token))
        else:
            a = stack.pop()
            b = stack.pop()
            if token == '+':
                result = a + b
            elif token == '-':
                result = a - b
            elif token == '*':
                result = a * b
            elif token == '/':
                result = a / b
            stack.append(result)
    return stack.pop()
expression = input("Enter prefix expression: ")
print("Result:", evaluate_prefix(expression))
