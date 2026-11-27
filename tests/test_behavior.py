"""Offline behavior checks. Execute ONLY fixed, trusted fixtures in this file.

Neither the normalizer nor the comparison API executes any source.
"""
import ast
import itertools
import unittest

from ast_clone.baseline import select_function
from ast_clone.normalizer import normalize_function
from ast_clone.rules import RULE_ORDER


R1 = """def f(x, a, b):
    if not x:
        return b()
    else:
        return a()
"""
R1_COMPARE = """def f(x):
    if not (x > 0):
        return "nonpositive"
    else:
        return "positive"
"""
R1_WRONG = """def f(x):
    if x <= 0:
        return "nonpositive"
    else:
        return "positive"
"""
R2 = """def f(a, b, c):
    if a():
        if b():
            return c()
    return None
"""
R2_NEGATED = """def f(a, b, c):
    if not a():
        if b():
            return c()
    return None
"""
R3 = """def f(x, a, b):
    if x:
        return a()
    return b()
"""
R3_BARE = """def f(x, a):
    if x:
        return
    return a()
"""
COMBINED = """def f(a, b, x, yes, no):
    if a():
        if b():
            return yes()
    if not x:
        return no()
    return yes()
"""
R2_ELSE = """def f(a, b, c):
    if a():
        if b():
            return c()
        else:
            return 2
    return 0
"""
R2_INTERVENING = """def f(a, b, c):
    if a():
        c()
        if b():
            return 1
    return 0
"""
R3_INTERVENING = """def f(x, a, b):
    if x:
        return a()
    b()
    return 3
"""
OPAQUE_TRY = """def f(x, a, b):
    try:
        if x:
            return a()
        return b()
    finally:
        a()
"""
TRUSTED = frozenset((R1, R1_COMPARE, R1_WRONG, R2, R2_NEGATED, R3, R3_BARE,
                     COMBINED, R2_ELSE, R2_INTERVENING, R3_INTERVENING, OPAQUE_TRY))


class Truth:
    def __init__(self, event_log, label, values):
        self.events = event_log
        self.label = label
        self.values = iter(values)

    def __bool__(self):
        self.events.append("bool:" + self.label)
        value = next(self.values)
        if isinstance(value, Exception):
            raise value
        return value


def action(events, name, result=None, error=None):
    def call():
        events.append("call:" + name)
        if error is not None:
            raise error
        return result
    return call


def load_fixture(source, rules=None):
    if source not in TRUSTED:
        raise AssertionError("Behavior tests accept only checked-in fixture strings")
    node = select_function(source)
    if rules is not None:
        node = normalize_function(node, rules).function
    module = ast.fix_missing_locations(ast.Module(body=[node], type_ignores=[]))
    namespace = {}
    # Deliberate execution only in offline tests, never reachable by product API.
    exec(compile(module, "<trusted-m2-fixture>", "exec", dont_inherit=True), namespace)
    return namespace["f"]


def observe(func, args_factory):
    events = []
    args = args_factory(events)
    try:
        value = func(*args)
        outcome = ("return", type(value).__name__, value)
    except Exception as exc:
        outcome = ("raise", type(exc).__name__, exc.args)
    return outcome, events


class BehaviorTests(unittest.TestCase):
    def check_pair(self, source, rules, args_factory):
        original = observe(load_fixture(source), args_factory)
        normalized = observe(load_fixture(source, rules), args_factory)
        self.assertEqual(original, normalized)
        return normalized

    def test_r1_nan_and_boundary(self):
        for x in (-1, 0, 1, float("nan")):
            with self.subTest(x=x):
                self.check_pair(R1_COMPARE, ("R1",), lambda _: (x,))
        self.assertNotEqual(load_fixture(R1_COMPARE)(float("nan")),
                            load_fixture(R1_WRONG)(float("nan")))

    def test_r1_truth_count_branch_and_exception(self):
        for value in (True, False, ValueError("truth failed")):
            with self.subTest(value=value):
                outcome, events = self.check_pair(R1, ("R1",), lambda log: (
                    Truth(log, "x", [value]), action(log, "a", 1), action(log, "b", 0)))
                self.assertEqual(events.count("bool:x"), 1)
                if isinstance(value, Exception):
                    self.assertEqual(outcome[0], "raise")
                    self.assertEqual(events, ["bool:x"])

    def test_r2_calls_truth_and_short_circuit(self):
        for a, b in itertools.product((True, False), repeat=2):
            with self.subTest(a=a, b=b):
                _, events = self.check_pair(R2, ("R2",), lambda log: (
                    action(log, "a", Truth(log, "a", [a])),
                    action(log, "b", Truth(log, "b", [b])),
                    action(log, "c", 9)))
                expected = ["call:a", "bool:a"]
                if a:
                    expected += ["call:b", "bool:b"]
                    if b:
                        expected += ["call:c"]
                self.assertEqual(events, expected)

    def test_r2_negation_and_exceptions(self):
        for a in (True, False):
            _, events = self.check_pair(R2_NEGATED, ("R2",), lambda log: (
                action(log, "a", Truth(log, "a", [a])),
                action(log, "b", error=ValueError("b")),
                action(log, "c", 9)))
            self.assertEqual("call:b" in events, not a)
        for source in (R2, R2_NEGATED):
            outcome, events = self.check_pair(source, ("R2",), lambda log: (
                action(log, "a", Truth(log, "a", [RuntimeError("truth")])),
                action(log, "b", True), action(log, "c", 9)))
            self.assertEqual(outcome[0], "raise")
            self.assertEqual(events, ["call:a", "bool:a"])

    def test_r3_return_values_and_exception(self):
        for x in (True, False):
            with self.subTest(x=x):
                self.check_pair(R3, ("R3",), lambda log: (
                    Truth(log, "x", [x]), action(log, "a", 5),
                    action(log, "b", error=ValueError("return expression"))))
                self.check_pair(R3_BARE, ("R3",), lambda log: (
                    x, action(log, "a", None)))

    def test_all_combinations_preserve_observations(self):
        for n in range(4):
            for rules in itertools.combinations(RULE_ORDER, n):
                for a, b, x in itertools.product((False, True), repeat=3):
                    with self.subTest(rules=rules, a=a, b=b, x=x):
                        self.check_pair(COMBINED, rules, lambda log: (
                            action(log, "a", a), action(log, "b", b),
                            Truth(log, "x", [x]), action(log, "yes", 7),
                            action(log, "no", -1)))

    def test_skipped_r2_preserves_else_and_intermediate_effect(self):
        for source in (R2_ELSE, R2_INTERVENING):
            for a, b in itertools.product((True, False), repeat=2):
                self.check_pair(source, ("R2",), lambda log: (
                    action(log, "a", a), action(log, "b", b),
                    action(log, "c", 3)))
            result = normalize_function(select_function(source), ("R2",))
            self.assertFalse(any(e.status == "applied" for e in result.events))

    def test_skipped_r3_and_try_finally(self):
        for source in (R3_INTERVENING, OPAQUE_TRY):
            for x in (True, False):
                self.check_pair(source, ("R3",), lambda log: (
                    x, action(log, "a", 1), action(log, "b", 2)))
            result = normalize_function(select_function(source), ("R3",))
            self.assertFalse(any(e.status == "applied" for e in result.events))

    def test_refuses_unregistered_fixture(self):
        with self.assertRaises(AssertionError):
            load_fixture("def f():\n    return 1234")
