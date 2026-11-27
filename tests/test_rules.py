"""Structural tests on fixed local examples; never execute sources."""
import ast
import unittest

from ast_clone.baseline import select_function
from ast_clone.rules import r1, r2, r3


def fn(source):
    return select_function(source)


def shape(node):
    return ast.dump(node, include_attributes=False)


class R1Tests(unittest.TestCase):
    def test_r1_matches_canonical(self):
        a = fn("def f(x):\n    if not (x > 0):\n        return 0\n    else:\n        return 1")
        b = fn("def f(x):\n    if x > 0:\n        return 1\n    else:\n        return 0")
        self.assertEqual(r1(a.body[0])[0], "applied")
        self.assertEqual(shape(a), shape(b))
        self.assertEqual(r1(a.body[0])[0], "already_canonical")

    def test_r1_missing_else(self):
        a = fn("def f(x):\n    if not x:\n        return 1\n    return 0")
        before = shape(a)
        self.assertEqual(r1(a.body[0]), ("skipped", "missing_else"))
        self.assertEqual(shape(a), before)

    def test_r1_complex_conditions(self):
        for cond in ("not not x", "not (x and y)", "not (x := y)", "not (x if y else 0)"):
            with self.subTest(cond=cond):
                a = fn(f"def f(x,y):\n    if {cond}:\n        return 1\n    else:\n        return 0")
                before = shape(a)
                self.assertEqual(r1(a.body[0]), ("skipped", "unsupported_condition"))
                self.assertEqual(shape(a), before)

    def test_r1_elif_and_opaque(self):
        for src in (
            "def f(x,y):\n    if not x:\n        return 1\n    elif y:\n        return 2",
            "def f(x,y):\n    if not x:\n        return 1\n    else:\n        while y:\n            break",
        ):
            a = fn(src)
            before = shape(a)
            self.assertEqual(r1(a.body[0])[0], "skipped")
            self.assertEqual(shape(a), before)

    def test_r1_does_not_change_comparison_operator(self):
        a = fn("def f(x):\n    if not (x > 0):\n        return 0\n    else:\n        return 1")
        r1(a.body[0])
        self.assertIsInstance(a.body[0].test.ops[0], ast.Gt)


class R2Tests(unittest.TestCase):
    def test_r2_matches_canonical(self):
        a = fn("def f(a,b):\n    if a:\n        if not b:\n            return 1\n    return 0")
        b = fn("def f(a,b):\n    if a and not b:\n        return 1\n    return 0")
        self.assertEqual(r2(a.body[0])[0], "applied")
        self.assertEqual(shape(a), shape(b))
        self.assertEqual(r2(a.body[0])[0], "already_canonical")

    def test_r2_outer_inner_else_and_intervening(self):
        for src, reason in (
            ("def f(a,b):\n    if a:\n        if b:\n            return 1\n    else:\n        return 0", "outer_else"),
            ("def f(a,b):\n    if a:\n        if b:\n            return 1\n        else:\n            return 0", "inner_else"),
            ("def f(a,b):\n    if a:\n        print(a)\n        if b:\n            return 1", "not_direct_nested_if"),
        ):
            with self.subTest(reason=reason):
                a = fn(src)
                before = shape(a)
                self.assertEqual(r2(a.body[0]), ("skipped", reason))
                self.assertEqual(shape(a), before)

    def test_r2_preserves_condition_order(self):
        a = fn("def f(a,b):\n    if a():\n        if b():\n            return 1")
        r2(a.body[0])
        self.assertEqual([v.func.id for v in a.body[0].test.values], ["a", "b"])

    def test_r2_complex_condition_skipped(self):
        a = fn("def f(a,b,c):\n    if a or b:\n        if c:\n            return 1")
        before = shape(a)
        self.assertEqual(r2(a.body[0]), ("skipped", "unsupported_condition"))
        self.assertEqual(shape(a), before)

    def test_r2_opaque_scope_skipped(self):
        a = fn("def f(a,b):\n    if a:\n        if b:\n            while b:\n                break")
        before = shape(a)
        self.assertEqual(r2(a.body[0]), ("skipped", "unsupported_scope"))
        self.assertEqual(shape(a), before)


class R3Tests(unittest.TestCase):
    def test_r3_matches_canonical(self):
        a = fn("def f(x):\n    if x:\n        return 1\n    return 0")
        b = fn("def f(x):\n    if x:\n        return 1\n    else:\n        return 0")
        self.assertEqual(r3(a.body, 0)[0], "applied")
        self.assertEqual(shape(a), shape(b))
        self.assertEqual(r3(a.body, 0)[0], "already_canonical")

    def test_r3_non_return_body(self):
        a = fn("def f(x):\n    if x:\n        x += 1\n    return 0")
        before = shape(a)
        self.assertEqual(r3(a.body, 0), ("skipped", "body_not_single_return"))
        self.assertEqual(shape(a), before)

    def test_r3_not_adjacent_and_different_scope(self):
        a = fn("def f(x):\n    if x:\n        return 1\n    print(x)\n    return 0")
        before = shape(a)
        self.assertEqual(r3(a.body, 0), ("skipped", "not_adjacent_return"))
        self.assertEqual(shape(a), before)
        a = fn("def f(x,y):\n    if x:\n        if y:\n            return 1\n    return 0")
        before = shape(a)
        self.assertEqual(r3(a.body[0].body, 0), ("skipped", "not_adjacent_return"))
        self.assertEqual(shape(a), before)

    def test_r3_preserves_bare_return_and_later_statements(self):
        a = fn("def f(x):\n    if x:\n        return\n    return None\n    print(x)")
        self.assertEqual(r3(a.body, 0)[0], "applied")
        self.assertIsNone(a.body[0].body[0].value)
        self.assertIsInstance(a.body[0].orelse[0].value, ast.Constant)
        self.assertIsInstance(a.body[1], ast.Expr)

    def test_r3_existing_else_is_not_replaced(self):
        a = fn("def f(x):\n    if x:\n        return 1\n    else:\n        print(x)\n    return 0")
        before = shape(a)
        self.assertEqual(r3(a.body, 0), ("skipped", "existing_else"))
        self.assertEqual(shape(a), before)
