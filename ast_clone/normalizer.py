"""Deterministic, guarded normalization of function ASTs. No input execution."""
from __future__ import annotations

import ast
from copy import deepcopy
from dataclasses import dataclass

from .baseline import select_function
from .matcher import MatchResult, compare_trees
from .rules import OPAQUE, RULES, RULE_ORDER, RuleEvent, r1, r2, r3
from .tree import function_to_tree

RULE_SCHEMA = "rules-v1"
Function = ast.FunctionDef | ast.AsyncFunctionDef


@dataclass(frozen=True, slots=True)
class NormalizationResult:
    function: Function
    enabled_rules: tuple[str, ...]
    events: tuple[RuleEvent, ...]
    passes: int


class NormalizationError(RuntimeError):
    """A normalization failed; no partial normalized result is returned."""
    def __init__(self, message: str, events: tuple[RuleEvent, ...] = ()):
        super().__init__(message)
        self.events = events


def _enabled(rules) -> tuple[str, ...]:
    if isinstance(rules, str):
        raise TypeError("Pass an iterable of rule IDs, not a string")
    selected = frozenset(rules)
    if not selected <= RULES:
        raise ValueError(f"Unknown rule: {selected - RULES}")
    return tuple(rule for rule in RULE_ORDER if rule in selected)


def _scan(statements: list[ast.stmt], path: str, rule: str, pass_index: int,
          events: list[RuleEvent]) -> bool:
    changed = False
    index = 0
    while index < len(statements):
        node = statements[index]
        here = f"{path}[{index}]"
        if isinstance(node, ast.If):
            if rule == "R1":
                status, reason = r1(node)
            elif rule == "R2":
                status, reason = r2(node)
            else:
                status, reason = r3(statements, index)
            events.append(RuleEvent(rule, status, reason, here, pass_index,
                                    getattr(node, "lineno", None)))
            changed |= status == "applied"
            changed |= _scan(node.body, here + ".body", rule, pass_index, events)
            changed |= _scan(node.orelse, here + ".orelse", rule, pass_index, events)
        elif isinstance(node, OPAQUE):
            events.append(RuleEvent(rule, "skipped", "unsupported_scope", here,
                                    pass_index, getattr(node, "lineno", None)))
        index += 1
    return changed


def normalize_function(function: Function, rules=RULE_ORDER) -> NormalizationResult:
    """Deep-copy and normalize within the approved statement scopes only.

    Input must be a valid, selected function AST. Raises on invalid limits,
    configuration or failed convergence; never returns partially rewritten trees.
    """
    function_to_tree(function)  # Enforce the baseline's representation limits.
    enabled = _enabled(rules)
    result = deepcopy(function)
    if not enabled:
        return NormalizationResult(result, enabled, (), 0)
    if isinstance(result, ast.AsyncFunctionDef) or any(
        isinstance(n, (ast.Yield, ast.YieldFrom)) for n in ast.walk(result)
    ):
        events = tuple(RuleEvent(rule, "skipped", "unsupported_function",
                                 "function", 1, getattr(result, "lineno", None))
                       for rule in enabled)
        return NormalizationResult(result, enabled, events, 1)

    events: list[RuleEvent] = []
    max_passes = 3 * sum(1 for _ in ast.walk(result)) + 1
    for pass_index in range(1, max_passes + 1):
        changed = False
        for rule in enabled:
            changed |= _scan(result.body, "body", rule, pass_index, events)
        if not changed:
            ast.fix_missing_locations(result)
            function_to_tree(result)
            return NormalizationResult(result, enabled, tuple(events), pass_index)
    events.append(RuleEvent("pipeline", "error", "nonconvergent",
                            "function", max_passes, None))
    raise NormalizationError("Normalization did not converge", tuple(events))


@dataclass(frozen=True, slots=True)
class NormalizedComparison:
    baseline: MatchResult
    normalized: MatchResult
    left: NormalizationResult
    right: NormalizationResult


def compare_normalized_sources(left: str, right: str, rules=RULE_ORDER,
                               left_name: str | None = None,
                               right_name: str | None = None) -> NormalizedComparison:
    enabled = _enabled(rules)
    a, b = select_function(left, left_name), select_function(right, right_name)
    raw = compare_trees(function_to_tree(a), function_to_tree(b))
    na, nb = normalize_function(a, enabled), normalize_function(b, enabled)
    # Validate the rewritten function in its original module context; a detached
    # function can lose future imports and other module-level compilation context.
    # Replacing the selected AST in a freshly parsed module is non-executing.
    for source, normalized in ((left, na), (right, nb)):
        module = ast.parse(source)
        target = normalized.function
        idx = next(i for i, node in enumerate(module.body)
                   if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef))
                   and node.name == target.name and node.lineno == target.lineno)
        module.body[idx] = target
        compile(module, "<normalized-source>", "exec", dont_inherit=True)
    matched = compare_trees(function_to_tree(na.function), function_to_tree(nb.function))
    return NormalizedComparison(raw, matched, na, nb)
