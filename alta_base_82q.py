def infix_to_postfix(expression: str) -> str:
    precedence = {'+': 1, '-': 1, '*': 2, '/': 2, '^': 3}
    stack = []
    result = []

    for ch in expression:
        # Ignore whitespace if present
        if ch == ' ':
            continue
        
        # If operand, append directly to output
        if ch.isalnum():
            result.append(ch)
        
        # If '(', push onto stack
        elif ch == '(':
            stack.append(ch)
        
        # If ')', pop until '(' is found
        elif ch == ')':
            while stack and stack[-1] != '(':
                result.append(stack.pop())
            if stack:
                stack.pop()  # Discard '('
        
        # If operator, pop higher or equal precedence operators
        else:
            while (stack and stack[-1] != '(' and
                   (precedence.get(stack[-1], 0) > precedence.get(ch, 0) or
                    (precedence.get(stack[-1], 0) == precedence.get(ch, 0) and ch != '^'))):
                result.append(stack.pop())
            stack.append(ch)

    # Pop remaining operators from the stack
    while stack:
        result.append(stack.pop())

    return "".join(result)


# Example usage
if __name__ == "__main__":
    test_cases = [
        "A+B*C",
        "(A+B)*C",
        "A+B*(C^D-E)^(F+G*H)-I"
    ]

    for expr in test_cases:
        print(f"Infix:   {expr}")
        print(f"Postfix: {infix_to_postfix(expr)}\n")
