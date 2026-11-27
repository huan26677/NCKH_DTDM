"""Sample witnessed non-clones without using the matcher or normalizer."""
from __future__ import annotations

import ast
from collections import Counter
import json
import math
import random

from experiments.generate_pairs import pair_id

HARD_OVERLAP = 0.94


def histogram(source):
    return Counter(type(n).__name__ for n in ast.walk(ast.parse(source)))


def overlap(left, right):
    numerator = sum(n * right.get(k, 0) for k, n in left.items())
    denominator = math.sqrt(sum(n*n for n in left.values()) * sum(n*n for n in right.values()))
    return numerator / denominator


def witness(a, b):
    left, right = a["verification"]["outcomes"], b["verification"]["outcomes"]
    # Dict order may differ after JSON round-trip; choose stable first witness.
    for key in sorted(left.keys() & right.keys()):
        if left[key] != right[key] and left[key]["type"] != "exception" and right[key]["type"] != "exception":
            return {"input": json.loads(key), "left_result": left[key], "right_result": right[key]}
    return None


def sample_negatives(functions, positives, seed):
    """One distinct negative per positive, preferring the same variant endpoint.

    Pair type matching reduces shortcuts. When no compatible negative exists
    for a CPython endpoint, substitute a synthetic endpoint with the same rule
    configuration; report the fallback. Never pair across source families or
    splits. Hardness is an AST node-kind histogram sampling heuristic only.
    """
    rng = random.Random(seed)
    rows = {f["id"]: f for f in functions}
    originals = sorted((f for f in functions if not f["variant_rules"]), key=lambda f: f["id"])
    variants = sorted((f for f in functions if f["variant_rules"]), key=lambda f: f["id"])
    hist = {f["id"]: histogram(f["source"]) for f in functions}
    selected, used, fallback = [], set(), 0
    cache = {}

    def candidates(right):
        if right["id"] not in cache:
            result = []
            for left in originals:
                if left["source_family_id"] == right["source_family_id"] or left["split"] != right["split"]:
                    continue
                proof = witness(left, right)
                if proof is None:
                    continue
                score = overlap(hist[left["id"]], hist[right["id"]])
                result.append((left, right, score, proof))
            cache[right["id"]] = result
        return [c for c in cache[right["id"]] if pair_id(c[0]["id"], c[1]["id"]) not in used]

    for index, pos in enumerate(sorted(positives, key=lambda p: p["id"])):
        right = rows[pos["right_id"]]
        pool = candidates(right)
        if not pool:
            options = [v for v in variants if v["split"] == right["split"]
                       and v["variant_rules"] == right["variant_rules"]]
            rng.shuffle(options)
            for alternative in options:
                pool = candidates(alternative)
                if pool:
                    fallback += 1
                    break
        if not pool:
            raise ValueError("No witnessed negative candidate for " + pos["id"])
        # Prefer same origin kind when both exist; alternate desired hardness.
        same_kind = [c for c in pool if c[0]["source_kind"] == c[1]["source_kind"]]
        pool = same_kind or pool
        hard = index % 2 == 0
        preferred = [c for c in pool if (c[2] >= HARD_OVERLAP) == hard]
        left, right, score, proof = rng.choice(preferred or pool)
        ident = pair_id(left["id"], right["id"])
        used.add(ident)
        selected.append({"id": ident, "left_id": left["id"], "right_id": right["id"],
                         "label": 0, "transformation": "none",
                         "hard_negative": score >= HARD_OVERLAP,
                         "structural_overlap": score, "split": left["split"],
                         "verification": {"method": "different source family + differing observed output",
                                          "status": "pass", "witness": proof}})
    return selected, fallback
