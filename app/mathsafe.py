"""Safe arithmetic: the LLM writes the expression, Python computes the number."""
import ast
import math
import operator as op

class MathError(ValueError):
    pass

_BIN = {ast.Add: op.add, ast.Sub: op.sub, ast.Mult: op.mul, ast.Div: op.truediv,
        ast.Pow: op.pow, ast.Mod: op.mod}
_UN = {ast.UAdd: op.pos, ast.USub: op.neg}
_FN = {"exp": math.exp, "log": math.log, "ln": math.log, "log10": math.log10,
       "log2": math.log2, "sqrt": math.sqrt, "abs": abs, "tanh": math.tanh}
_CONST = {"pi": math.pi, "e": math.e}


def safe_eval(expr: str) -> float:
    if not isinstance(expr, str) or not expr.strip() or len(expr) > 300:
        raise MathError("empty or too long expression")
    expr = (expr.replace("×", "*").replace("÷", "/").replace("−", "-")
                .replace("^", "**").replace("·", "*").strip())
    try:
        tree = ast.parse(expr, mode="eval")
    except SyntaxError as e:
        raise MathError(f"bad expression: {e}") from e

    def ev(n):
        if isinstance(n, ast.Expression):
            return ev(n.body)
        if isinstance(n, ast.Constant) and isinstance(n.value, (int, float)) and not isinstance(n.value, bool):
            return n.value
        if isinstance(n, ast.Name) and n.id in _CONST:
            return _CONST[n.id]
        if isinstance(n, ast.UnaryOp) and type(n.op) in _UN:
            return _UN[type(n.op)](ev(n.operand))
        if isinstance(n, ast.BinOp) and type(n.op) in _BIN:
            a, b = ev(n.left), ev(n.right)
            if isinstance(n.op, ast.Pow) and abs(b) > 1000:
                raise MathError("exponent too large")
            return _BIN[type(n.op)](a, b)
        if isinstance(n, ast.Call) and isinstance(n.func, ast.Name) and n.func.id in _FN and not n.keywords:
            return _FN[n.func.id](*[ev(a) for a in n.args])
        raise MathError("unsupported element in expression")

    try:
        return float(ev(tree))
    except (ZeroDivisionError, OverflowError, ValueError) as e:
        raise MathError(str(e)) from e


def fmt(v: float) -> str:
    if float(v).is_integer():
        return f"{int(v):,}"
    return f"{round(v, 6):,}"
