import ast
import unittest

from ast_clone import parse_python_source, extract_top_level_functions
from ast_clone.tree import TreeNode, function_to_tree, tree_size, MAX_NODES, MAX_DEPTH


def make_tree(code):
    return function_to_tree(extract_top_level_functions(parse_python_source(code))[0])


def field(node, label):
    return next(child for child in node.children if child.label == label)


class TreeTests(unittest.TestCase):
    def test_exact_return_fields(self):
        t = make_tree("def f():\n    return 1")
        ret = field(t, "field:body:list").children[0]
        self.assertEqual(t.label, "ast:FunctionDef")
        self.assertEqual(ret, TreeNode("ast:Return", (
            TreeNode("field:value:value", (
                TreeNode("ast:Constant", (
                    TreeNode("field:value:value", (TreeNode("scalar:int:1"),)),
                    TreeNode("field:kind:value", (TreeNode("scalar:NoneType:None"),)),
                )),
            )),
        )))
        self.assertGreater(tree_size(t), 3)

    def test_positions_comments_ignored(self):
        self.assertEqual(make_tree("def f():\n    return 1"),
                         make_tree("# comment\n\ndef f():\n    return 1 # x"))

    def test_branch_fields_order_and_empty(self):
        t = make_tree("def f(x):\n    if x:\n        return 1\n    return 0")
        node = field(t, "field:body:list").children[0]
        self.assertEqual([c.label for c in node.children],
                         ["field:test:value", "field:body:list", "field:orelse:list"])
        self.assertEqual(node.children[-1].children, ())
        self.assertNotEqual(t, make_tree("def f(x):\n    if x:\n        return 0\n    return 1"))

    def test_statement_order(self):
        self.assertNotEqual(make_tree("def f():\n    a=1\n    b=2"),
                            make_tree("def f():\n    b=2\n    a=1"))

    def test_keep_names_literals_and_types(self):
        self.assertNotEqual(make_tree("def f():\n    return True"),
                            make_tree("def f():\n    return 1"))
        self.assertNotEqual(make_tree("def f():\n    return 1"),
                            make_tree("def g():\n    return 1"))

    def test_async_root_and_nested_selection(self):
        t = parse_python_source("async def f():\n    def inner():\n        pass\n    return 1\nclass C:\n    def g(self):\n        pass")
        fs = extract_top_level_functions(t)
        self.assertEqual([f.name for f in fs], ["f"])
        self.assertEqual(function_to_tree(fs[0]).label, "ast:AsyncFunctionDef")

    def test_reject_non_function(self):
        with self.assertRaises(TypeError):
            function_to_tree(ast.parse("x=1"))

    def test_size_and_depth_limits(self):
        with self.assertRaises(ValueError):
            make_tree("def f():\n" + "    pass\n" * MAX_NODES)
        t = TreeNode("leaf")
        for _ in range(MAX_DEPTH):
            t = TreeNode("parent", (t,))
        with self.assertRaises(ValueError):
            tree_size(t)

    def test_no_execution(self):
        t = make_tree("def f():\n    raise RuntimeError('must not run')")
        self.assertGreater(tree_size(t), 1)
