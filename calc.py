"""
Simple safe calculator REPL.
Saves no state. Supports numbers, + - * / // % **, unary +/-, parentheses,
and selected math functions/constants (sin, cos, tan, sqrt, log, exp, pi, e, etc.).
"""

import math
import operator
import ast

# Allowed binary operators
ALLOWED_OPERATORS = {
    ast.Add: operator.add,
    ast.Sub: operator.sub,
    ast.Mult: operator.mul,
    ast.Div: operator.truediv,
    ast.FloorDiv: operator.floordiv,
    ast.Mod: operator.mod,
    ast.Pow: operator.pow,
}

# Allowed unary operators
ALLOWED_UNARY_OPERATORS = {
    ast.UAdd: operator.pos,
    ast.USub: operator.neg,
}

# Allowed math functions and constants
ALLOWED_NAMES = {
    "sin": math.sin,
    "cos": math.cos,
    "tan": math.tan,
    "sqrt": math.sqrt,
    "log": math.log,
    "exp": math.exp,
    "pi": math.pi,
    "e": math.e,
}


def evaluate_expression(expr):
    """
    Safely evaluate a mathematical expression.
    """
    try:
        # Parse the expression into an AST
        tree = ast.parse(expr, mode='eval')

        # Validate and evaluate the AST
        return evaluate_ast(tree.body)
    except Exception as e:
        raise ValueError(f"Invalid expression: {e}")


def evaluate_ast(node):
    """
    Recursively evaluate an AST node.
    """
    if isinstance(node, ast.BinOp):  # Binary operations (e.g., +, -, *, /)
        if type(node.op) in ALLOWED_OPERATORS:
            left = evaluate_ast(node.left)
            right = evaluate_ast(node.right)
            return ALLOWED_OPERATORS[type(node.op)](left, right)
        else:
            raise ValueError(f"Unsupported binary operator: {type(node.op).__name__}")

    elif isinstance(node, ast.UnaryOp):  # Unary operations (e.g., +, -)
        if type(node.op) in ALLOWED_UNARY_OPERATORS:
            operand = evaluate_ast(node.operand)
            return ALLOWED_UNARY_OPERATORS[type(node.op)](operand)
        else:
            raise ValueError(f"Unsupported unary operator: {type(node.op).__name__}")

    elif isinstance(node, ast.Num):  # Numbers
        return node.n

    elif isinstance(node, ast.Name):  # Math functions/constants
        if node.id in ALLOWED_NAMES:
            return ALLOWED_NAMES[node.id]
        else:
            raise ValueError(f"Unsupported name: {node.id}")

    elif isinstance(node, ast.Call):  # Function calls
        if isinstance(node.func, ast.Name) and node.func.id in ALLOWED_NAMES:
            func = ALLOWED_NAMES[node.func.id]
            args = [evaluate_ast(arg) for arg in node.args]
            return func(*args)
        else:
            raise ValueError(f"Unsupported function call: {node.func.id}")

    else:
        raise ValueError(f"Unsupported expression: {type(node).__name__}")


def calculator_repl():
    """
    Run a simple calculator REPL.
    """
    print("Simple Calculator. Type 'exit' to quit.")
    while True:
        try:
            expr = input(">>> ")
            if expr.lower() in {"exit", "quit"}:
                break
            result = evaluate_expression(expr)
            print(result)
        except Exception as e:
            print(e)


if __name__ == "__main__":
    calculator_repl()
    