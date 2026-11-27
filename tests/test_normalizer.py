import ast
import itertools
import unittest
from unittest.mock import patch

from ast_clone.baseline import select_function
from ast_clone.normalizer import normalize_function, compare_normalized_sources, NormalizationError
from ast_clone.rules import RULE_ORDER

R1 = "def f(x):\n    if not x:\n        return 0\n    else:\n        return 1"
R2 = "def f(a,b):\n    if a:\n        if b:\n            return 1\n    return 0"
R3 = "def f(x):\n    if not x:\n        return 0\n    return 1"
COMBINED = "def f(a,b,x):\n    if a:\n        if b:\n            return 2\n    if not x:\n        return 0\n    return 1"


def dump(node):
    return ast.dump(node, include_attributes=False)


class NormalizerTests(unittest.TestCase):
    def test_all_eight_configurations_and_idempotence(self):
        source = select_function(COMBINED)
        before = dump(source)
        for n in range(4):
            for rules in itertools.combinations(RULE_ORDER, n):
                with self.subTest(rules=rules):
                    result = normalize_function(source, rules)
                    repeat = normalize_function(result.function, rules)
                    self.assertEqual(dump(result.function), dump(repeat.function))
                    self.assertEqual(result.enabled_rules, rules)
                    self.assertFalse(any(e.status == "applied" for e in repeat.events))
                    self.assertTrue(all(e.rule in rules for e in result.events))
                    self.assertEqual(dump(source), before)
                    self.assertIsNot(source, result.function)

    def test_each_rule_independently(self):
        for rule, code in (("R1", R1), ("R2", R2), ("R3", R3)):
            with self.subTest(rule=rule):
                result = normalize_function(select_function(code), (rule,))
                self.assertTrue(any(e.rule == rule and e.status == "applied" for e in result.events))

    def test_zero_rules_baseline(self):
        result = compare_normalized_sources(R1, R3, ())
        self.assertEqual(result.baseline, result.normalized)
        self.assertEqual(result.left.events, ())
        self.assertEqual(result.left.passes, 0)

    def test_r2_then_r3(self):
        canonical = "def f(a,b):\n    if a and b:\n        return 1\n    else:\n        return 0"
        result = compare_normalized_sources(R2, canonical, ("R3", "R2"))
        self.assertEqual(result.normalized.distance, 0)
        self.assertEqual([e.rule for e in result.left.events if e.status == "applied"], ["R2", "R3"])

    def test_r3_then_r1(self):
        canonical = "def f(x):\n    if x:\n        return 1\n    else:\n        return 0"
        result = compare_normalized_sources(R3, canonical, ("R1", "R3"))
        self.assertEqual(result.normalized.distance, 0)
        self.assertEqual([e.rule for e in result.left.events if e.status == "applied"], ["R3", "R1"])

    def test_opaque_scopes_unchanged(self):
        for source in (
            "def f(x):\n    while x:\n        if not x:\n            return 0\n        else:\n            return 1",
            "def f(x):\n    try:\n        if x:\n            return 1\n        return 0\n    finally:\n        pass",
            "def f(x):\n    def g():\n        if x:\n            return 1\n        return 0\n    return g",
            "def f(x):\n    match x:\n        case _:\n            if x:\n                return 1\n            return 0",
            "async def f(x):\n    if x:\n        return 1\n    return 0",
            "def f(x):\n    yield x\n    if x:\n        return 1\n    return 0",
        ):
            with self.subTest(source=source):
                a = select_function(source)
                result = normalize_function(a)
                self.assertEqual(dump(a), dump(result.function))
                self.assertTrue(any(e.status == "skipped" and e.reason.startswith("unsupported") for e in result.events))

    def test_nested_eligible_if_traversed(self):
        src = "def f(x,y):\n    if x:\n        if not y:\n            return 1\n        else:\n            return 0"
        result = normalize_function(select_function(src), ("R1",))
        self.assertTrue(any(e.node_path == "body[0].body[0]" and e.status == "applied" for e in result.events))

    def test_long_chain_local_only(self):
        src = "def f(a,b,c):\n    if a:\n        if b:\n            if c:\n                return 1"
        result = normalize_function(select_function(src), ("R2",))
        self.assertIsInstance(result.function.body[0].test, ast.BoolOp)
        self.assertIsInstance(result.function.body[0].body[0], ast.If)
        self.assertEqual(len(result.function.body[0].test.values), 2)
        self.assertEqual(dump(result.function), dump(normalize_function(result.function, ("R2",)).function))

    def test_invalid_configuration_input_and_limit(self):
        with self.assertRaises(ValueError):
            normalize_function(select_function(R1), ("R4",))
        with self.assertRaises(TypeError):
            normalize_function(select_function(R1), "R1")
        with self.assertRaises(TypeError):
            normalize_function(ast.parse("x=1"))
        with self.assertRaises(ValueError):
            normalize_function(select_function("def f():\n" + "    pass\n"*1501))
        with self.assertRaises(SyntaxError):
            compare_normalized_sources("def f(:", R1)

    def test_nonconvergence_raises_no_partial_result(self):
        a = select_function(R1)
        before = dump(a)
        with patch("ast_clone.normalizer.r1", return_value=("applied", "simulated")):
            with self.assertRaises(NormalizationError) as e:
                normalize_function(a, ("R1",))
        self.assertEqual(e.exception.events[-1].reason, "nonconvergent")
        self.assertEqual(dump(a), before)

    def test_never_executes_module_or_function(self):
        src = "raise RuntimeError('do not run')\ndef f(x):\n    if x:\n        return 1\n    return 0"
        result = compare_normalized_sources(src, src)
        self.assertEqual(result.normalized.distance, 0)

    def test_deterministic_log_and_order(self):
        a = select_function(COMBINED)
        left = normalize_function(a, ("R1", "R2", "R3"))
        right = normalize_function(a, ("R3", "R2", "R1"))
        self.assertEqual(left.events, right.events)
        self.assertEqual(dump(left.function), dump(right.function))
