import unittest

from ast_clone.tree import TreeNode
from ast_clone.matcher import UnitCostConfig, tree_distance, compare_trees, similarity_from_distance
from ast_clone.parser import parse_python_source, extract_top_level_functions
from ast_clone.tree import function_to_tree


def from_source(source):
    return function_to_tree(extract_top_level_functions(parse_python_source(source))[0])


class MatcherTests(unittest.TestCase):
    def test_costs(self):
        c = UnitCostConfig()
        a, b = TreeNode("a"), TreeNode("b")
        self.assertEqual((c.insert(a), c.delete(a), c.rename(a, b), c.rename(a, a)),
                         (1, 1, 1, 0))

    def test_identical(self):
        a = from_source("def f(x):\n    return x + 1")
        b = from_source("def f(x):\n    return x + 1")
        self.assertEqual(tree_distance(a, b), 0)

    def test_relabel(self):
        self.assertEqual(tree_distance(TreeNode("a"), TreeNode("b")), 1)
        a = from_source("def f():\n    return 1")
        b = from_source("def f():\n    return 2")
        self.assertEqual(tree_distance(a, b), 1)

    def test_insert_delete(self):
        a, b = TreeNode("r"), TreeNode("r", (TreeNode("x"),))
        self.assertEqual(tree_distance(a, b), 1)
        self.assertEqual(tree_distance(b, a), 1)

    def test_order_matters(self):
        x, y = TreeNode("x"), TreeNode("y")
        self.assertEqual(tree_distance(TreeNode("r", (x, y)), TreeNode("r", (y, x))), 2)

    def test_repeated_labels_are_distinct_nodes(self):
        a = TreeNode("r", (TreeNode("x"), TreeNode("x")))
        b = TreeNode("r", (TreeNode("x"),))
        self.assertEqual(tree_distance(a, b), 1)

    def test_symmetry_and_structure(self):
        a = from_source("def f(x):\n    if x:\n        return 1\n    return 0")
        b = from_source("def f(x):\n    return x")
        self.assertGreater(tree_distance(a, b), 0)
        self.assertEqual(tree_distance(a, b), tree_distance(b, a))

    def test_invalid_tree(self):
        with self.assertRaises(TypeError):
            tree_distance("x", TreeNode("r"))
        with self.assertRaises(TypeError):
            tree_distance(TreeNode("r", ("invalid",)), TreeNode("r"))


class SimilarityTests(unittest.TestCase):
    def test_endpoints(self):
        self.assertEqual(similarity_from_distance(0, 10, 10), 1.0)
        self.assertEqual(similarity_from_distance(1, 1, 1), 0.0)

    def test_formula_and_symmetry(self):
        self.assertAlmostEqual(similarity_from_distance(4, 10, 12), 1 - 4/21)
        self.assertEqual(similarity_from_distance(4, 10, 12),
                         similarity_from_distance(4, 12, 10))

    def test_invalid_inputs(self):
        for args in ((-1, 1, 1), (2, 1, 1), (0, 1, 2), (0, 0, 1)):
            with self.subTest(args=args), self.assertRaises(ValueError):
                similarity_from_distance(*args)
        for args in ((True, 1, 1), (1, 1.5, 1)):
            with self.subTest(args=args), self.assertRaises(TypeError):
                similarity_from_distance(*args)

    def test_same_size_not_equal(self):
        a = from_source("def f():\n    return 1")
        b = from_source("def f():\n    return 2")
        result = compare_trees(a, b)
        self.assertEqual(result.left_size, result.right_size)
        self.assertEqual(result.distance, 1)
        self.assertLess(result.similarity, 1)
        self.assertEqual(compare_trees(a, a).similarity, 1)
