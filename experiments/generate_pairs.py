"""Independent positive-pair generator for trusted M3 fixtures.

Only fixed project recipes and curated excerpts are compiled/executed offline.
The matcher and normalizer are deliberately not imported or used to assign labels.
"""
from __future__ import annotations

import ast
from copy import deepcopy
import hashlib
import json
from pathlib import Path
from typing import Any

from experiments.corpus import SEED, VERSION, trusted_sources

ROOT = Path(__file__).resolve().parents[1]
POOL = ROOT / "data" / "positive_pool.json"


def sha(text):
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def shape(source):
    return ast.dump(ast.parse(source), include_attributes=False)


def encoded(value):
    """JSON representation including result type, with bytes/tuples preserved."""
    if isinstance(value, bytes):
        return {"type": "bytes", "value": value.hex()}
    if isinstance(value, tuple):
        return {"type": "tuple", "value": [encoded(v) for v in value]}
    if value is None or type(value) in (bool, int, float, str):
        return {"type": type(value).__name__, "value": value}
    raise TypeError("Unexpected fixture value")


def case_key(args):
    return json.dumps([encoded(a) for a in args], sort_keys=True, ensure_ascii=True)


def _observe_generated(source, cases):
    # Private helper: callers are restricted to fixed trusted_sources and the
    # independently constructed variants below. No user files/manifest input.
    namespace = {"__builtins__": {"abs": abs, "min": min, "max": max,
                                  "isinstance": isinstance, "bytes": bytes}}
    node = ast.parse(source)
    assert len(node.body) == 1 and isinstance(node.body[0], ast.FunctionDef)
    exec(compile(node, "<trusted-corpus>", "exec", dont_inherit=True), namespace)
    fn = namespace[node.body[0].name]
    result = {}
    for args in cases:
        try:
            value = encoded(fn(*args))
        except Exception as exc:
            value = {"type": "exception", "value": [type(exc).__name__, str(exc)]}
        result[case_key(args)] = value
    return result


def simple(expr):
    banned = (ast.BoolOp, ast.IfExp, ast.NamedExpr, ast.Yield, ast.YieldFrom,
              ast.Await, ast.Lambda, ast.ListComp, ast.SetComp, ast.DictComp, ast.GeneratorExp)
    return isinstance(expr, (ast.Name, ast.Constant, ast.Compare, ast.Call)) and not any(
        isinstance(n, banned) for n in ast.walk(expr))


def one_return(items):
    return len(items) == 1 and isinstance(items[0], ast.Return)


def rewrite(source, rule):
    """Independently construct equivalent variants at a reviewed top-level site."""
    module = ast.parse(source)
    body = module.body[0].body
    for i in range(len(body)-1, -1, -1):
        node = body[i]
        if not isinstance(node, ast.If) or not one_return(node.body):
            continue
        if rule == "R1" and one_return(node.orelse) and simple(node.test):
            node.test = ast.UnaryOp(op=ast.Not(), operand=node.test)
            node.body, node.orelse = node.orelse, node.body
        elif rule == "R2" and not node.orelse and isinstance(node.test, ast.BoolOp) and isinstance(node.test.op, ast.And) and len(node.test.values) == 2 and all(simple(v) for v in node.test.values):
            a,b = node.test.values
            node.test = a
            node.body = [ast.If(test=b, body=node.body, orelse=[])]
        elif rule == "R3" and one_return(node.orelse):
            body.insert(i+1, node.orelse[0])
            node.orelse = []
        elif rule == "R3" and not node.orelse and i+1 < len(body) and isinstance(body[i+1], ast.Return):
            node.orelse = [body.pop(i+1)]
        else:
            continue
        ast.fix_missing_locations(module)
        result = ast.unparse(module) + "\n"
        if shape(result) == shape(source):
            raise AssertionError("No-op rewrite")
        return result
    return None


def record(meta, source, rules, outcomes):
    orig_id = meta["id"]
    key = orig_id if not rules else orig_id + "-" + "+".join(rules)
    return {**{k:v for k,v in meta.items() if k not in ("cases","source","id")},
            "id": key, "original_id": orig_id, "source": source, "source_sha256": sha(source),
            "ast_sha256": sha(shape(source)), "variant_rules": list(rules), "split": None,
            "verification": {"method": "offline fixed fixture", "cases": len(outcomes),
                             "status": "pass", "outcomes": outcomes}}


def pair_id(a,b):
    return "P-" + sha("|".join(sorted((a,b))))[:24]


def positive_pair(original, variant):
    a,b = original["id"],variant["id"]
    return {"id": pair_id(a,b), "left_id": a, "right_id": b, "label": 1,
            "transformation": "+".join(variant["variant_rules"]), "hard_negative": False,
            "structural_overlap": None, "split": None,
            "verification": {"method": "independent guarded rewrite + equal trusted observations",
                             "cases": variant["verification"]["cases"], "status": "pass"}}


def build_positive_pool():
    import platform
    functions, pairs, rejected = [], [], []
    seen = set()
    for meta in trusted_sources():
        src = meta["source"]
        outcomes = _observe_generated(src, meta["cases"])
        if any(v["type"] == "exception" for v in outcomes.values()):
            raise ValueError(f"Original fixture exception: {meta['id']}")
        orig = record(meta,src,(),outcomes)
        if orig["ast_sha256"] in seen:
            raise ValueError(f"Duplicate original AST: {orig['id']}")
        functions.append(orig)
        seen.add(orig["ast_sha256"])
        # All three single rules; a fixed subset has independently combined changes.
        configs = [("R1",),("R2",),("R3",)]
        if meta["source_kind"] == "project_ai_authored" and meta["origin"]["parameter"] == 2:
            configs.append(("R1","R2","R3") if meta["stratum"] == "recipe_r2" else ("R1","R3"))
        for rules in configs:
            current = src
            for rule in rules:
                current = rewrite(current,rule)
                if current is None:
                    break
            if current is None:
                rejected.append({"original_id":orig["id"], "rules":list(rules), "reason":"no_eligible_site"})
                continue
            after = _observe_generated(current,meta["cases"])
            if after != outcomes:
                rejected.append({"original_id":orig["id"],"rules":list(rules),"reason":"behavior_mismatch"})
                continue
            v = record(meta,current,rules,after)
            if v["ast_sha256"] in seen:
                rejected.append({"original_id":orig["id"],"rules":list(rules),"reason":"duplicate_ast"})
                continue
            seen.add(v["ast_sha256"])
            functions.append(v)
            pairs.append(positive_pair(orig,v))
    return {"schema": VERSION,"seed": SEED,"python":platform.python_version(),
            "stage":"positive_pool","functions":functions,"pairs":pairs,"rejected":rejected}


def write_json(path, value):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(value,ensure_ascii=True,indent=2,sort_keys=True)+"\n",encoding="utf-8")


def main():
    data=build_positive_pool()
    write_json(POOL,data)
    print(f"Originals: {sum(not f['variant_rules'] for f in data['functions'])}; "
          f"positive pairs: {len(data['pairs'])}; rejected: {len(data['rejected'])}")
    from collections import Counter
    print("Rules:",dict(Counter(p["transformation"] for p in data["pairs"])))
    print("Rejections:",dict(Counter(r["reason"] for r in data["rejected"])))


if __name__=="__main__":
    main()
