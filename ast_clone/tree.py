"""Ordered, labeled AST representation shared by every AST configuration."""
from __future__ import annotations

import ast
from dataclasses import dataclass

SCHEMA = "ast-fields-v1"
MAX_NODES = 1500
MAX_DEPTH = 80


@dataclass(frozen=True, slots=True)
class TreeNode:
    label: str
    children: tuple[TreeNode, ...] = ()


def tree_size(tree: TreeNode) -> int:
    """Count representation nodes (not raw AST nodes)."""
    if not isinstance(tree, TreeNode):
        raise TypeError("Expected TreeNode")
    stack = [(tree, 1)]
    count = 0
    while stack:
        node, depth = stack.pop()
        if not isinstance(node, TreeNode) or not isinstance(node.label, str):
            raise TypeError("Invalid tree node")
        if not isinstance(node.children, tuple):
            raise TypeError("Children must be a tuple")
        count += 1
        if count > MAX_NODES or depth > MAX_DEPTH:
            raise ValueError("Tree exceeds size/depth limit")
        stack.extend((child, depth + 1) for child in node.children)
    return count


def function_to_tree(function: ast.FunctionDef | ast.AsyncFunctionDef) -> TreeNode:
    """Preserve AST fields and child order, ignoring source positions."""
    if not isinstance(function, (ast.FunctionDef, ast.AsyncFunctionDef)):
        raise TypeError("Expected FunctionDef or AsyncFunctionDef")
    count = 0

    def reserve(depth: int) -> None:
        nonlocal count
        count += 1
        if count > MAX_NODES or depth > MAX_DEPTH:
            raise ValueError("AST representation exceeds size/depth limit")

    def convert(value: object, depth: int) -> TreeNode:
        reserve(depth)
        if isinstance(value, ast.AST):
            fields = []
            for name, item in ast.iter_fields(value):
                reserve(depth + 1)
                if isinstance(item, list):
                    children = tuple(convert(v, depth + 2) for v in item)
                    fields.append(TreeNode(f"field:{name}:list", children))
                else:
                    fields.append(TreeNode(f"field:{name}:value",
                                           (convert(item, depth + 2),)))
            return TreeNode(f"ast:{type(value).__name__}", tuple(fields))
        if type(value) not in (type(None), bool, int, float, complex, str, bytes, type(Ellipsis)):
            raise TypeError(f"Unsupported AST field value: {type(value).__name__}")
        return TreeNode(f"scalar:{type(value).__name__}:{value!r}")

    return convert(function, 1)
