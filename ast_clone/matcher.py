"""Exact ordered tree edit distance with APTED, unit edit costs."""
from dataclasses import dataclass

from apted import APTED, Config

from .tree import TreeNode, tree_size


class UnitCostConfig(Config):
    def insert(self, node):
        return 1

    def delete(self, node):
        return 1

    def rename(self, node1, node2):
        return int(node1.label != node2.label)

    def children(self, node):
        return node.children


def tree_distance(left: TreeNode, right: TreeNode) -> int:
    """Compute exact TED, with no normalization or threshold."""
    tree_size(left)
    tree_size(right)
    distance = APTED(left, right, UnitCostConfig()).compute_edit_distance()
    if type(distance) is not int or distance < 0:
        raise RuntimeError("Unexpected APTED distance")
    return distance


def similarity_from_distance(distance: int, left_size: int, right_size: int) -> float:
    """Normalize unit-cost TED using a valid edit-script upper bound."""
    if any(type(v) is not int for v in (distance, left_size, right_size)):
        raise TypeError("Distance and sizes must be integers")
    if left_size < 1 or right_size < 1:
        raise ValueError("Trees must be nonempty")
    bound = left_size + right_size - 1
    if not abs(left_size - right_size) <= distance <= bound:
        raise ValueError("Distance outside valid unit-cost bounds")
    return 1.0 - distance / bound


@dataclass(frozen=True, slots=True)
class MatchResult:
    left_size: int
    right_size: int
    distance: int
    similarity: float


def compare_trees(left: TreeNode, right: TreeNode) -> MatchResult:
    n, m = tree_size(left), tree_size(right)
    d = tree_distance(left, right)
    return MatchResult(n, m, d, similarity_from_distance(d, n, m))
