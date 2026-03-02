import ast
from radon.complexity import cc_visit
from radon.metrics import mi_visit


def analyze_code(code: str) -> dict:
    try:
        tree = ast.parse(code)
    except SyntaxError as e:
        raise ValueError(f"Invalid Python syntax: {e}")

    functions = [node for node in ast.walk(tree) if isinstance(node, ast.FunctionDef)]
    function_count = len(functions)

    complexity_results = cc_visit(code)
    avg_complexity = (
        sum(c.complexity for c in complexity_results) / len(complexity_results)
        if complexity_results else 0
    )

    maintainability = mi_visit(code, True)

    total_lines = len(code.splitlines())

    return {
        "function_count": function_count,
        "avg_complexity": round(avg_complexity, 2),
        "maintainability_index": round(maintainability, 2),
        "total_lines": total_lines,
    }