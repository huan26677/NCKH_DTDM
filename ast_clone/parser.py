"""Phan tich cu phap Python, KHONG chay ma nguon dau vao."""

import ast
from collections import Counter


def parse_python_source(source: str) -> ast.Module:
    """Tra ve AST cua ma Python; SyntaxError neu ma khong hop le."""
    if not isinstance(source, str):
        raise TypeError("source phai la chuoi Python")
    return ast.parse(source)


def extract_top_level_functions(
    tree: ast.Module,
) -> list[ast.FunctionDef | ast.AsyncFunctionDef]:
    """Lay cac ham duoc dinh nghia truc tiep o cap tep.

    Prototype chua lay ham long nhau hoac phuong thuc trong class.
    """
    if not isinstance(tree, ast.Module):
        raise TypeError("tree phai la ast.Module")
    return [
        node
        for node in tree.body
        if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef))
    ]


def summarize_function(node: ast.FunctionDef | ast.AsyncFunctionDef) -> dict[str, object]:
    """Thong ke so nut AST chi de quan sat, KHONG phai diem tuong dong."""
    if not isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):
        raise TypeError("node phai la ham Python")
    counts = Counter(type(child).__name__ for child in ast.walk(node))
    return {"name": node.name, "total_nodes": sum(counts.values()), "node_types": dict(sorted(counts.items()))}
