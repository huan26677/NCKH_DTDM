"""Validate source/label integrity against trusted recipes; never execute manifest text."""
from __future__ import annotations

import argparse
import ast
from collections import Counter
import json
from pathlib import Path

from experiments.dataset import SPLITS, assign_families, compact_function, make_dataset, statistics
from experiments.generate_pairs import ROOT, build_positive_pool, pair_id, sha, shape, write_json
from experiments.negative_pairs import HARD_OVERLAP, histogram, overlap

MANIFEST = ROOT / "data" / "manifest.json"


def require(test, reason):
    if not test:
        raise ValueError(reason)


def validate(data, trusted=None):
    trusted = build_positive_pool() if trusted is None else trusted
    require(data["schema"] == trusted["schema"] and data["seed"] == trusted["seed"], "schema/seed mismatch")
    require(data["stage"] in ("pool","split"), "unknown stage")
    require(data["python"] == trusted["python"], "Python version mismatch")
    require(data["rejected"] == trusted["rejected"], "rejection log mismatch")
    require(data["hard_overlap_sampling_cutoff"] == HARD_OVERLAP, "hardness sampling mismatch")
    require(data["license_notices"] == ["data/licenses/PSF-Python-3.14.7.txt"], "license notice metadata")
    require((ROOT / data["license_notices"][0]).is_file(), "missing license")
    funcs, pairs = data["functions"], data["pairs"]
    reference = {f["id"]: f for f in trusted["functions"]}
    rows = {f["id"]: f for f in funcs}
    require(len(rows) == len(funcs) and set(rows) == set(reference), "missing/duplicate/unknown function")
    final = data["stage"] == "split"
    assignment = assign_families(trusted["functions"],data["seed"]) if final else {}
    require(data["family_assignment"] == assignment, "unexpected family assignment")
    seen_source, seen_ast = set(), set()
    for f in funcs:
        expected = compact_function(reference[f["id"]])
        expected["split"] = assignment.get(expected["source_family_id"])
        require(f == expected, "function provenance/content mismatch: " + f["id"])
        require(sha(f["source"]) == f["source_sha256"] and sha(shape(f["source"])) == f["ast_sha256"], "hash mismatch")
        require(f["source_sha256"] not in seen_source and f["ast_sha256"] not in seen_ast, "duplicate source/AST")
        seen_source.add(f["source_sha256"])
        seen_ast.add(f["ast_sha256"])
        # Compile for validation only; do NOT exec.
        compile(ast.parse(f["source"]), "<manifest-validation>", "exec", dont_inherit=True)
        o = rows[f["original_id"]]
        require(not o["variant_rules"] and o["source_family_id"] == f["source_family_id"]
                and o["split"] == f["split"], "lineage leakage")
    require(120 <= sum(not f["variant_rules"] for f in funcs) <= 180, "original count")
    expected_pos = {p["id"]: p for p in trusted["pairs"]}
    seen_pairs, pos_ids = set(), set()
    hist = {f["id"]: histogram(f["source"]) for f in funcs}
    for p in pairs:
        a,b = rows[p["left_id"]],rows[p["right_id"]]
        pid = pair_id(a["id"],b["id"])
        require(p["id"] == pid and pid not in seen_pairs, "duplicate/invalid pair")
        seen_pairs.add(pid)
        require(a["id"] != b["id"] and a["split"] == b["split"] == p["split"], "cross-split pair")
        require(type(p["label"]) is int and p["label"] in (0,1), "label")
        require(not a["variant_rules"] and bool(b["variant_rules"]), "pair endpoint type")
        if p["label"] == 1:
            expected = dict(expected_pos.get(pid,{}))
            expected["split"] = a["split"]
            require(p == expected, "positive lineage/rewrite metadata")
            require(a["original_id"] == b["original_id"] and a["ast_sha256"] != b["ast_sha256"], "positive lineage/no-op")
            require(a["verification"]["observation_sha256"] == b["verification"]["observation_sha256"], "positive observation mismatch")
            pos_ids.add(pid)
        else:
            require(a["source_family_id"] != b["source_family_id"] and a["contract"] != b["contract"], "negative family/contract")
            require(p["transformation"] == "none" and p["verification"]["status"] == "pass", "negative metadata")
            w = p["verification"]["witness"]
            key = json.dumps(w["input"], sort_keys=True, ensure_ascii=True)
            ao,bo = reference[a["id"]]["verification"]["outcomes"],reference[b["id"]]["verification"]["outcomes"]
            require(key in ao and key in bo and ao[key] == w["left_result"] and bo[key] == w["right_result"]
                    and ao[key] != bo[key] and ao[key]["type"] != "exception" and bo[key]["type"] != "exception", "invalid negative witness")
            score = overlap(hist[a["id"]],hist[b["id"]])
            require(abs(p["structural_overlap"] - score) < 1e-12 and p["hard_negative"] == (score >= HARD_OVERLAP), "invalid hard-negative metadata")
    require(pos_ids == set(expected_pos), "missing positive pair")
    counts = Counter(p["label"] for p in pairs)
    require(counts[0] >= 250 and counts[1] >= 250, "insufficient pairs")
    require(counts[0] == counts[1], "unbalanced sampling")
    require(any(p["hard_negative"] for p in pairs), "missing hard negatives")
    stats = statistics(funcs,pairs)
    require(data["statistics"] == stats, "incorrect statistics")
    if final:
        require(set(stats) == set(SPLITS), "missing split")
        require([stats[s]["families"] for s in SPLITS] == [18,6,6], "family split ratio")
        for s in SPLITS:
            require(stats[s]["positive"] > 0 and stats[s]["negative"] > 0 and stats[s]["hard_negative"] > 0, "split missing class/hard negatives")
            require(all(stats[s]["positive_transformations"].get(r,0)>0 for r in ("R1","R2","R3")), "split missing rule group")
    return stats


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--manifest",type=Path,default=MANIFEST)
    p.add_argument("--build-pool",action="store_true")
    args = p.parse_args()
    trusted = build_positive_pool()
    if args.build_pool:
        data = make_dataset(False,trusted)
        validate(data,trusted)
        write_json(args.manifest,data)
    else:
        data = json.loads(args.manifest.read_text(encoding="utf-8"))
    stats=validate(data,trusted)
    print("PASS: provenance, unique sources/AST, all labels/witnesses, counts and split")
    print(json.dumps(stats,indent=2,ensure_ascii=True))

if __name__=="__main__":
    main()
