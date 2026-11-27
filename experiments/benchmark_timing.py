"""M5-04 uncached timing: deterministic size-stratified subset, serial paired runs."""
from __future__ import annotations
import ast
import csv
from datetime import datetime, timezone
from pathlib import Path
import platform
import statistics
import subprocess
from time import perf_counter_ns

from ast_clone.baseline import select_function
from ast_clone.normalizer import normalize_function
from ast_clone.tree import function_to_tree, tree_size
from ast_clone.matcher import compare_trees
from experiments.run_official import verify, test_split, file_sha, OUTPUT, ROOT
from experiments.evaluation_data import write
from experiments.run_ast_variants import CONFIGS

RESULTS=ROOT/"results"
METHODS=("AST","Full")
REPEATS=3
WARMUPS=1


def choose_pairs(functions,pairs):
    # Use raw represented node count only; no labels, scores or predictions.
    sizes={k:tree_size(function_to_tree(select_function(v["source"]))) for k,v in functions.items()}
    ranked=sorted(pairs,key=lambda p:(sizes[p["left_id"]]+sizes[p["right_id"]],p["id"]))
    sample=[]
    for b,name in enumerate(("small","medium","large")):
        group=ranked[b*len(ranked)//3:(b+1)*len(ranked)//3]
        if len(group)<3:
            raise ValueError("Insufficient size stratum")
        for i in (0,len(group)//2,len(group)-1):
            p=group[i]
            sample.append((name,p,sizes[p["left_id"]]+sizes[p["right_id"]]))
    return sample


def measure(a,b,method):
    t0=perf_counter_ns()
    left,right=select_function(a),select_function(b)
    t1=perf_counter_ns()
    if method=="Full":
        normalized=[]
        for node in (left,right):
            res=normalize_function(node,CONFIGS["Full"])
            node=res.function
            compile(ast.fix_missing_locations(ast.Module(body=[node],type_ignores=[])),
                    "<normalized-fixture>","exec",dont_inherit=True)
            normalized.append(node)
        left,right=normalized
    t2=perf_counter_ns()
    trees=[function_to_tree(n) for n in (left,right)]
    t3=perf_counter_ns()
    match=compare_trees(*trees)
    t4=perf_counter_ns()
    return {"left_size":match.left_size,"right_size":match.right_size,
            "distance":match.distance,"score":match.similarity,
            "parse_ms":(t1-t0)/1e6,"normalize_ms":(t2-t1)/1e6,
            "tree_ms":(t3-t2)/1e6,"apted_ms":(t4-t3)/1e6,"total_ms":(t4-t0)/1e6}


def csv_write(path,rows):
    with path.open("x",encoding="utf-8",newline="") as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0]))
        w.writeheader()
        w.writerows(rows)


def hardware():
    import json
    cmd="Get-CimInstance Win32_Processor | Select-Object Name,NumberOfCores,NumberOfLogicalProcessors | ConvertTo-Json -Compress"
    cpu=json.loads(subprocess.check_output(["powershell","-NoProfile","-Command",cmd],text=True))
    ram=int(subprocess.check_output(["powershell","-NoProfile","-Command","(Get-CimInstance Win32_ComputerSystem).TotalPhysicalMemory"],text=True))
    return {"cpu":cpu,"ram_bytes":ram,"platform":platform.platform(),"python":platform.python_version()}


def run():
    import json
    if any((RESULTS/p).exists() for p in ("timing.csv","timing_summary.csv","timing_metadata.json")):
        raise FileExistsError("Timing artifacts exist; do not overwrite")
    lock,data=verify()
    official=json.loads(OUTPUT.read_text(encoding="utf-8"))
    if official["lock"]!=lock:
        raise ValueError("Official lock mismatch")
    functions,pairs,_=test_split(lock,data)
    expected={m:{r["id"]:r for r in official["rows"][m]} for m in METHODS}
    rows=[]
    sample=choose_pairs(functions,pairs)
    for index,(stratum,p,n) in enumerate(sample):
        a,b=(functions[p[k]]["source"] for k in ("left_id","right_id"))
        for method in METHODS:
            for _ in range(WARMUPS):
                measure(a,b,method)
        for rep in range(1,REPEATS+1):
            # Alternate order to reduce systematic warmup drift.
            order=METHODS if (index+rep)%2 else METHODS[::-1]
            for method in order:
                r=measure(a,b,method)
                ref=expected[method][p["id"]]
                if ref["status"]!="ok" or r["score"]!=ref["score"] or r["distance"]!=ref["distance"]:
                    raise ValueError("Timing score differs from frozen result")
                rows.append({"pair_id":p["id"],"stratum":stratum,"raw_nodes_total":n,
                             "method":method,"repeat":rep,**r})
        print(f"Timing {index+1}/{len(sample)}",flush=True)
    summary=[]
    for stratum in ("small","medium","large","all"):
        for method in METHODS:
            selected=[r for r in rows if r["method"]==method and (stratum=="all" or r["stratum"]==stratum)]
            item={"stratum":stratum,"method":method,"pairs":len({r["pair_id"] for r in selected}),"measurements":len(selected),
                  "min_raw_nodes":min(r["raw_nodes_total"] for r in selected),"max_raw_nodes":max(r["raw_nodes_total"] for r in selected)}
            for phase in ("parse_ms","normalize_ms","tree_ms","apted_ms","total_ms"):
                values=[r[phase] for r in selected]
                item.update({phase+"_median":statistics.median(values),phase+"_mean":statistics.mean(values),
                             phase+"_stdev":statistics.stdev(values),phase+"_min":min(values),phase+"_max":max(values)})
            summary.append(item)
    csv_write(RESULTS/"timing.csv",rows)
    csv_write(RESULTS/"timing_summary.csv",summary)
    write(RESULTS/"timing_metadata.json",{"official_sha256":file_sha(OUTPUT),"dataset_sha256":lock["dataset_sha256"],
          "lock_sha256":official["metadata"]["lock_sha256"],"hardware":hardware(),"apted":lock["apted"],
          "measured_utc":datetime.now(timezone.utc).isoformat(),"repeats":REPEATS,"warmups_per_pair_method":WARMUPS,
          "selection":"rank raw summed represented nodes then pair ID, three equal-count strata, first/middle/last each",
          "sample":[{"stratum":s,"id":p["id"],"raw_nodes_total":n} for s,p,n in sample],
          "conditions":"serial single process; no distance cache; no concurrent experiment; alternating method order; warmups excluded; OS load not controlled",
          "scope":"parse=select_function incl compile; normalize=Full normalization+compile (AST no-op); tree=conversion; APTED=compare_trees incl sizes; total sum; no IO or JVM",
          "jplag_timing":"official batch only; not comparable to serial per-pair AST"})
    print("Timing rows",len(rows))
    for r in summary:
        print(r["stratum"],r["method"],"median_ms",r["total_ms_median"],"sd",r["total_ms_stdev"])


if __name__=="__main__":
    run()
