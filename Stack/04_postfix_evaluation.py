# Postfix Expression Evaluation
def evaluate_postfix(expression):
    stack = []
    for token in expression.split():
        if token.lstrip('-').isdigit():
            stack.append(int(token))
        else:
            a = stack.pop()  # First popped
            b = stack.pop()  # Second popped
            if token == '+':
                result = b + a
            elif token == '-':
                result = b - a
            elif token == '*':
                result = b * a
            elif token == '/':
                result = b / a
            stack.append(result)
    return stack.pop()
expression = input("Enter postfix expression: ")
print("Result:", evaluate_postfix(expression))
