"""Guarded one-way AST rewrites (rules-v1). No execution of input code."""
from __future__ import annotations

import ast
from dataclasses import dataclass

RULE_ORDER = ("R2", "R3", "R1")
RULES = frozenset(RULE_ORDER)
OPAQUE = (ast.For, ast.AsyncFor, ast.While, ast.Try, ast.TryStar,
          ast.With, ast.AsyncWith, ast.Match, ast.FunctionDef,
          ast.AsyncFunctionDef, ast.ClassDef)
COMPLEX = (ast.BoolOp, ast.IfExp, ast.NamedExpr, ast.Await,
           ast.Yield, ast.YieldFrom, ast.Lambda, ast.ListComp,
           ast.SetComp, ast.DictComp, ast.GeneratorExp)


@dataclass(frozen=True, slots=True)
class RuleEvent:
    rule: str
    status: str
    reason: str
    node_path: str
    pass_index: int
    lineno: int | None


def simple_condition(node: ast.expr) -> bool:
    return isinstance(node, (ast.Name, ast.Constant, ast.Compare, ast.Call)) and not any(
        isinstance(n, COMPLEX) for n in ast.walk(node)
    )


def contains_opaque(body: list[ast.stmt]) -> bool:
    return any(isinstance(n, OPAQUE) for stmt in body for n in ast.walk(stmt))


def single_if(body: list[ast.stmt]) -> bool:
    return len(body) == 1 and isinstance(body[0], ast.If)


def r1(node: ast.If) -> tuple[str, str]:
    """Mutate only an eligible direct-not if/else node in a working AST."""
    if not node.orelse:
        return "skipped", "missing_else"
    if single_if(node.body) or single_if(node.orelse):
        return "skipped", "ambiguous_nested_branch"
    if contains_opaque(node.body + node.orelse):
        return "skipped", "unsupported_scope"
    test = node.test
    if not (isinstance(test, ast.UnaryOp) and isinstance(test.op, ast.Not)):
        if simple_condition(test):
            return "already_canonical", "already_canonical"
        return "skipped", "unsupported_condition"
    if not simple_condition(test.operand):
        return "skipped", "unsupported_condition"
    node.test = test.operand
    node.body, node.orelse = node.orelse, node.body
    return "applied", "inverted_direct_not"


def r2_condition(node: ast.expr) -> bool:
    return simple_condition(node) or (
        isinstance(node, ast.UnaryOp) and isinstance(node.op, ast.Not)
        and simple_condition(node.operand)
    )


def r2(node: ast.If) -> tuple[str, str]:
    if node.orelse:
        return "skipped", "outer_else"
    if not single_if(node.body):
        if isinstance(node.test, ast.BoolOp) and isinstance(node.test.op, ast.And):
            return "already_canonical", "existing_and"
        return "skipped", "not_direct_nested_if"
    inner = node.body[0]
    if inner.orelse:
        return "skipped", "inner_else"
    if not r2_condition(node.test) or not r2_condition(inner.test):
        return "skipped", "unsupported_condition"
    if contains_opaque(inner.body):
        return "skipped", "unsupported_scope"
    node.test = ast.copy_location(ast.BoolOp(op=ast.And(), values=[node.test, inner.test]), node.test)
    node.body = inner.body
    return "applied", "merged_direct_nested_if"


def r3(statements: list[ast.stmt], index: int) -> tuple[str, str]:
    """Normalize only adjacent statements in the same list."""
    node = statements[index]
    if not isinstance(node, ast.If):
        raise TypeError("Expected If statement")
    if len(node.body) != 1 or not isinstance(node.body[0], ast.Return):
        return "skipped", "body_not_single_return"
    if node.orelse:
        if len(node.orelse) == 1 and isinstance(node.orelse[0], ast.Return):
            return "already_canonical", "existing_else_return"
        return "skipped", "existing_else"
    if index + 1 >= len(statements) or not isinstance(statements[index + 1], ast.Return):
        return "skipped", "not_adjacent_return"
    node.orelse = [statements.pop(index + 1)]
    return "applied", "moved_adjacent_return"
