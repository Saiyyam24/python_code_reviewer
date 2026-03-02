from radon.complexity import cc_visit
from radon.metrics import mi_visit
import ast

def analyze_code(code: str):
    tree = ast.parse(code)

    # Count functions
    functions = [node for node in ast.walk(tree) if isinstance(node, ast.FunctionDef)]
    function_count = len(functions)

    # Cyclomatic complexity
    complexity_results = cc_visit(code)
    avg_complexity = (
        sum(c.complexity for c in complexity_results) / len(complexity_results)
        if complexity_results else 0
    )

    # Maintainability index
    maintainability = mi_visit(code, True)

    # Total lines
    total_lines = len(code.splitlines())

    return {
        "function_count": function_count,
        "avg_complexity": round(avg_complexity, 2),
        "maintainability_index": round(maintainability, 2),
        "total_lines": total_lines,
    }