"""Build compact manifest records from trusted observations."""
from __future__ import annotations

from collections import Counter, defaultdict
import json
import random

from experiments.generate_pairs import build_positive_pool, sha
from experiments.negative_pairs import sample_negatives, HARD_OVERLAP

SPLITS = ("train", "validation", "test")
# Fixed stratification by recipe/source category, never by similarity or labels.
ALLOCATION = {"recipe_r2": (7, 2, 3), "recipe_other": (7, 3, 2), "cpython": (4, 1, 1)}


def assign_families(functions, seed):
    groups = defaultdict(set)
    for f in functions:
        groups[f["stratum"]].add(f["source_family_id"])
    assignment = {}
    rng = random.Random(seed)
    for stratum, counts in ALLOCATION.items():
        families = sorted(groups[stratum])
        if len(families) != sum(counts):
            raise ValueError("Unexpected number of groups in " + stratum)
        rng.shuffle(families)
        start = 0
        for name, count in zip(SPLITS, counts):
            for family in families[start:start+count]:
                if family in assignment:
                    raise ValueError("Family in multiple strata")
                assignment[family] = name
            start += count
    if set(assignment) != {f["source_family_id"] for f in functions}:
        raise ValueError("Unassigned source family")
    return assignment


def compact_function(f):
    result = dict(f)
    v = f["verification"]
    result["verification"] = {k: val for k,val in v.items() if k != "outcomes"}
    result["verification"]["observation_sha256"] = sha(
        json.dumps(v["outcomes"], sort_keys=True, ensure_ascii=True, separators=(",",":")))
    return result


def statistics(functions, pairs):
    rows = {f["id"]: f for f in functions}
    result = {}
    for split in sorted({f["split"] or "pool" for f in functions}):
        fs = [f for f in functions if (f["split"] or "pool") == split]
        ps = [p for p in pairs if (p["split"] or "pool") == split]
        original = [f for f in fs if not f["variant_rules"]]
        result[split] = {
            "families": len({f["source_family_id"] for f in fs}),
            "originals": len(original), "functions": len(fs),
            "original_sources": dict(Counter(f["source_kind"] for f in original)),
            "positive": sum(p["label"] == 1 for p in ps),
            "negative": sum(p["label"] == 0 for p in ps),
            "hard_negative": sum(p["hard_negative"] for p in ps),
            "positive_transformations": dict(Counter(p["transformation"] for p in ps if p["label"] == 1)),
            "pair_sources": dict(Counter(str(p["label"]) + ":" + "|".join(sorted({
                rows[p["left_id"]]["source_kind"], rows[p["right_id"]]["source_kind"]}))
                for p in ps)),
        }
    return result


def make_dataset(final=False, positive_pool=None):
    from copy import deepcopy
    pool = deepcopy(positive_pool) if positive_pool is not None else build_positive_pool()
    functions, positives = pool["functions"], pool["pairs"]
    assignment = assign_families(functions, pool["seed"]) if final else {}
    rows = {f["id"]: f for f in functions}
    if final:
        for f in functions:
            f["split"] = assignment[f["source_family_id"]]
        for p in positives:
            p["split"] = rows[p["left_id"]]["split"]
    negatives, fallback = sample_negatives(functions, positives, pool["seed"])
    pairs = sorted(positives + negatives, key=lambda p:p["id"])
    compact = sorted(map(compact_function, functions), key=lambda f:f["id"])
    return {"schema": pool["schema"], "seed":pool["seed"],"python":pool["python"],
            "stage":"split" if final else "pool",
            "family_assignment": assignment, "hard_overlap_sampling_cutoff": HARD_OVERLAP,
            "negative_endpoint_fallbacks": fallback, "functions": compact, "pairs": pairs,
            "rejected": pool["rejected"], "statistics": statistics(compact,pairs),
            "license_notices": ["data/licenses/PSF-Python-3.14.7.txt"],
            "limitations": [
                "AI-authored parameterized recipes; CPython excerpts are a small supplemental stratum.",
                "Finite trusted observations are not a general equivalence proof.",
                "Labels encode project provenance/guarded rewrites and witnessed distinct contracts.",
                "CPython endpoints can lack compatible negatives; report source strata and fallbacks.",
                "Human member review not independently confirmed; no threshold or test score selected."
            ]}
