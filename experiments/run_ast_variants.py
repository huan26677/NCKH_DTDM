"""Score eight AST configurations on the same frozen development pairs."""
import argparse
import ast
from concurrent.futures import ProcessPoolExecutor
from dataclasses import asdict
from pathlib import Path
from time import perf_counter

from ast_clone.baseline import select_function
from ast_clone.matcher import compare_trees
from ast_clone.normalizer import normalize_function, RULE_SCHEMA
from ast_clone.tree import function_to_tree, SCHEMA
from experiments.evaluation_data import load_split, pair_fields, write, RESULTS

CONFIGS = {"AST": (), "R1": ("R1",), "R2": ("R2",), "R3": ("R3",),
           "Full": ("R1","R2","R3"), "No_R1": ("R2","R3"),
           "No_R2": ("R1","R3"), "No_R3": ("R1","R2")}


def score(a, b, rules, cache=None):
    start = perf_counter()
    left, right = select_function(a), select_function(b)
    parsed = perf_counter()
    logs = []
    trees = []
    for node in (left, right):
        if rules:
            result = normalize_function(node, rules)
            node = result.function
            logs.append([asdict(e) for e in result.events])
            compile(ast.fix_missing_locations(ast.Module(body=[node], type_ignores=[])),
                    "<normalized-fixture>", "exec", dont_inherit=True)
        else:
            logs.append([])
        trees.append(function_to_tree(node))
    prepared = perf_counter()
    key = tuple(trees)
    cached = cache is not None and key in cache
    match = cache[key] if cached else compare_trees(*trees)
    if cache is not None and not cached:
        cache[key] = match
    end = perf_counter()
    return {**asdict(match), "score": match.similarity, "status": "ok",
            "logs": logs, "cache_hit": cached, "parse_ms": (parsed-start)*1000,
            "prepare_ms": (prepared-parsed)*1000, "apted_ms": (end-prepared)*1000,
            "elapsed_ms": (end-start)*1000}


def score_pair(job):
    p,a,b=job
    rows=[]
    cache={}
    for method,rules in CONFIGS.items():
        try:
            result=score(a,b,rules,cache)
        except (ValueError, SyntaxError, TypeError, RuntimeError, RecursionError) as exc:
            result={"status":"error","score":None,"reason":f"{type(exc).__name__}: {exc}"}
        rows.append({**pair_fields(p),"method":method,**result})
    return rows


def run(split="validation", workers=4):
    functions,pairs,metadata = load_split(split)
    metadata.update(tree_schema=SCHEMA, rule_schema=RULE_SCHEMA, cost="unit",
                    formula="1-d/(n+m-1)", configurations=CONFIGS,
                    workers=workers, timing_scope="per pair/config parse + preparation + APTED or exact same-tree-pair cache lookup; parallel wall timing not benchmark")
    rows = []
    jobs=[(p,functions[p["left_id"]]["source"],functions[p["right_id"]]["source"]) for p in pairs]
    start=perf_counter()
    with ProcessPoolExecutor(max_workers=workers) as pool:
        for i,batch in enumerate(pool.map(score_pair,jobs),1):
            rows.extend(batch)
            if i%20==0 or i==len(jobs):
                print(f"AST: {i}/{len(jobs)} pairs across eight configs",flush=True)
    metadata["elapsed_ms"]=(perf_counter()-start)*1000
    rows.sort(key=lambda r:(r["method"],r["id"]))
    return {"metadata":metadata,"rows":rows}


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--split", choices=("train","validation"),default="validation")
    p.add_argument("--output",type=Path,default=RESULTS/"ast_validation.json")
    p.add_argument("--workers",type=int,choices=range(1,9),default=4)
    args=p.parse_args()
    write(args.output,run(args.split,args.workers))

if __name__=="__main__":
    main()
