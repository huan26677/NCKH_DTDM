"""Chay: python -m unittest discover -s tests -v"""

import ast
import unittest

from ast_clone import extract_top_level_functions, parse_python_source, summarize_function


class ParserTests(unittest.TestCase):
    def test_extracts_two_top_level_functions(self):
        tree = parse_python_source("def one():\n    return 1\n\nasync def two():\n    return 2\n")
        self.assertEqual([f.name for f in extract_top_level_functions(tree)], ["one", "two"])

    def test_nested_and_class_functions_are_out_of_initial_scope(self):
        tree = parse_python_source("def outer():\n    def inner():\n        pass\n\nclass C:\n    def method(self):\n        pass\n")
        self.assertEqual([f.name for f in extract_top_level_functions(tree)], ["outer"])

    def test_invalid_syntax_raises(self):
        with self.assertRaises(SyntaxError):
            parse_python_source("def broken(:\n pass")

    def test_parse_never_executes_input(self):
        tree = parse_python_source("raise RuntimeError('khong duoc chay')")
        self.assertIsInstance(tree, ast.Module)

    def test_summary_contains_if_and_return_nodes(self):
        tree = parse_python_source("def f(x):\n    if x:\n        return 1\n    return 0\n")
        data = summarize_function(extract_top_level_functions(tree)[0])
        self.assertEqual(data["name"], "f")
        self.assertEqual(data["node_types"]["If"], 1)
        self.assertEqual(data["node_types"]["Return"], 2)


if __name__ == "__main__":
    unittest.main()
