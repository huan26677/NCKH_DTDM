"""Reusable baseline for source selection and comparison; never execute input."""
from __future__ import annotations

import ast
from dataclasses import dataclass

from .matcher import MatchResult, compare_trees
from .parser import parse_python_source, extract_top_level_functions
from .tree import function_to_tree

MAX_SOURCE_BYTES = 256 * 1024


def select_function(source: str, name: str | None = None) -> ast.FunctionDef | ast.AsyncFunctionDef:
    """Select exactly one top-level function, with explicit names for ambiguity."""
    if not isinstance(source, str):
        raise TypeError("Source must be text")
    if len(source.encode("utf-8")) > MAX_SOURCE_BYTES:
        raise ValueError("Source exceeds 256 KiB UTF-8 limit")
    tree = parse_python_source(source)
    # Compilation validates additional syntax constraints; it does not run code.
    compile(tree, "<input-source>", "exec")
    functions = extract_top_level_functions(tree)
    if name is not None:
        functions = [f for f in functions if f.name == name]
    if len(functions) != 1:
        if not functions:
            raise ValueError("No matching top-level function")
        raise ValueError("Multiple matching functions; specify a unique function name")
    return functions[0]


@dataclass(frozen=True, slots=True)
class FunctionComparison:
    left_name: str
    right_name: str
    match: MatchResult


def compare_sources(left: str, right: str, left_name: str | None = None,
                    right_name: str | None = None) -> FunctionComparison:
    a = select_function(left, left_name)
    b = select_function(right, right_name)
    return FunctionComparison(a.name, b.name,
                              compare_trees(function_to_tree(a), function_to_tree(b)))
