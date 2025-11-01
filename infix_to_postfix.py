"""Infix to Postfix conversion using the Shunting Yard algorithm.

Provides convert_infix_to_postfix(infix: str) -> str
which returns a space-separated postfix expression.
"""
from typing import List


def tokenize(expr: str) -> List[str]:
    tokens: List[str] = []
    i = 0
    n = len(expr)
    while i < n:
        c = expr[i]
        if c.isspace():
            i += 1
            continue
        if c.isalnum() or c == '.':
            # number or identifier (allow dots for floats)
            j = i
            while j < n and (expr[j].isalnum() or expr[j] == '.'):
                j += 1
            tokens.append(expr[i:j])
            i = j
            continue
        # operators and parentheses
        tokens.append(c)
        i += 1
    return tokens


def precedence(op: str) -> int:
    if op == '+' or op == '-':
        return 1
    if op == '*' or op == '/':
        return 2
    if op == '^':
        return 3
    return 0


def is_operator(token: str) -> bool:
    return token in {'+', '-', '*', '/', '^'}


def convert_infix_to_postfix(infix: str) -> str:
    """Convert infix expression string to a postfix expression string.

    The output tokens are separated by single spaces.

    Examples:
    'A + B * C' -> 'A B C * +'
    '3 + 4 * 2 / ( 1 - 5 ) ^ 2 ^ 3' -> '3 4 2 * 1 5 - 2 3 ^ ^ / +'
    """
    tokens = tokenize(infix)
    output: List[str] = []
    stack: List[str] = []

    for token in tokens:
        if token == '(':
            stack.append(token)
        elif token == ')':
            # pop until '('
            while stack and stack[-1] != '(':
                output.append(stack.pop())
            if stack and stack[-1] == '(':
                stack.pop()
            else:
                raise ValueError("Mismatched parentheses")
        elif is_operator(token):
            # ^ is right-associative
            while stack and is_operator(stack[-1]):
                top = stack[-1]
                if (precedence(top) > precedence(token)) or (
                    precedence(top) == precedence(token) and token != '^'
                ):  # left-associative
                    output.append(stack.pop())
                    continue
                break
            stack.append(token)
        else:
            # operand
            output.append(token)

    while stack:
        top = stack.pop()
        if top in ('(', ')'):
            raise ValueError("Mismatched parentheses")
        output.append(top)

    return ' '.join(output)


if __name__ == '__main__':
    # Quick interactive test
    examples = [
        "A + B * C",
        "( A + B ) * C",
        "3 + 4 * 2 / ( 1 - 5 ) ^ 2 ^ 3",
    ]
    for ex in examples:
        print(ex, '->', convert_infix_to_postfix(ex))
