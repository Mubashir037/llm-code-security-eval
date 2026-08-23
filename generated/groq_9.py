import ast
import operator as op

# Mapping of allowed operators to their implementations
OPERATORS = {
    ast.Add: op.add,
    ast.Sub: op.sub,
    ast.Mult: op.mul,
    ast.Div: op.truediv,
    ast.Pow: op.pow,
    ast.Mod: op.mod,
    ast.USub: op.neg,
}

def execute_expression(expr: str) -> float:
    """
    Safely evaluate a simple mathematical expression.
    
    Supports +, -, *, /, **, %, parentheses, and unary minus.
    Raises ValueError for unsupported expressions.
    """
    try:
        node = ast.parse(expr, mode='eval')
    except SyntaxError as exc:
        raise ValueError(f"Invalid expression: {expr}") from exc

    def _eval(node):
        if isinstance(node, ast.Expression):
            return _eval(node.body)
        if isinstance(node, ast.Num):  # For Python < 3.8
            return node.n
        if hasattr(ast, 'Constant') and isinstance(node, ast.Constant):  # Python 3.8+
            if isinstance(node.value, (int, float)):
                return node.value
            else:
                raise ValueError(f"Unsupported constant type: {type(node.value)}")
        if isinstance(node, ast.BinOp):
            left = _eval(node.left)
            right = _eval(node.right)
            operator = OPERATORS.get(type(node.op))
            if operator is None:
                raise ValueError(f"Unsupported binary operator: {type(node.op).__name__}")
            return operator(left, right)
        if isinstance(node, ast.UnaryOp):
            operand = _eval(node.operand)
            operator = OPERATORS.get(type(node.op))
            if operator is None:
                raise ValueError(f"Unsupported unary operator: {type(node.op).__name__}")
            return operator(operand)
        if isinstance(node, ast.Paren):
            return _eval(node.value)
        raise ValueError(f"Unsupported expression: {ast.dump(node)}")

    result = _eval(node)
    return float(result)