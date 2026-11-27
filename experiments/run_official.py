"""M5 holdout runner. Reuse locked M4 algorithms without changing locked files."""
from __future__ import annotations
import hashlib
import json
import platform
from importlib.metadata import version
import subprocess
import math
from pathlib import Path
from datetime import datetime, timezone
from unittest.mock import patch

from experiments.evaluation_data import ROOT, MANIFEST, digest, pair_fields, write
from experiments import run_ast_variants as ast_runner, run_jplag as jplag
from experiments.select_thresholds import METHODS, LOCKED_FILES, stable_rows
from experiments.metrics import common_ids, evaluate, valid_row
from ast_clone.matcher import similarity_from_distance

LOCK = ROOT / "results/m4/threshold_lock.json"
LOCK_SHA = "8f40833b7b010c02e3f340ad650242b1f78a1e5ac2b0bdbfe179ef4f49e41e71"
OUTPUT = ROOT / "results/official_results.json"


def file_sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def git(*args):
    return subprocess.check_output(["git",*args],cwd=ROOT,text=True).strip()


def verify():
    if file_sha(LOCK)!=LOCK_SHA:
        raise ValueError("M4 lock changed")
    lock=json.loads(LOCK.read_text(encoding="utf-8"))
    if set(lock["code_sha256"])!=set(LOCKED_FILES) or any(file_sha(ROOT/p)!=h for p,h in lock["code_sha256"].items()):
        raise ValueError("Locked code changed")
    if git("merge-base","--is-ancestor",lock["code_commit"],"HEAD") != "":
        raise ValueError("Invalid commit ancestry")
    if platform.python_version()!=lock["python"] or version("apted")!=lock["apted"]:
        raise ValueError("Python/APTED version mismatch")
    if file_sha(jplag.JAR)!=lock["jplag"]["jar_sha256"]:
        raise ValueError("JAR changed")
    v=subprocess.run(["java","-version"],capture_output=True,text=True,check=True)
    if (v.stdout+v.stderr).strip()!=lock["jplag"]["java"]:
        raise ValueError("Java version changed")
    data=json.loads(MANIFEST.read_text(encoding="utf-8"))
    if digest(data)!=lock["dataset_sha256"] or data["seed"]!=lock["seed"] or data["stage"]!="split":
        raise ValueError("Dataset changed")
    if set(lock["thresholds"])!=set(METHODS) or any(type(t) not in (int,float) or not math.isfinite(t) for t in lock["thresholds"].values()):
        raise ValueError("Incomplete threshold lock")
    if lock["ast_configurations"]!={k:list(v) for k,v in ast_runner.CONFIGS.items()}:
        raise ValueError("AST configs changed")
    return lock,data


def test_split(lock,data):
    """Only callable after verify; selection is by frozen manifest, not score."""
    functions={f["id"]:f for f in data["functions"] if f["split"]=="test"}
    pairs=sorted((p for p in data["pairs"] if p["split"]=="test"),key=lambda p:p["id"])
    if len(pairs)!=174 or sum(p["label"] for p in pairs)!=87:
        raise ValueError("Unexpected test counts")
    if any(p["left_id"] not in functions or p["right_id"] not in functions for p in pairs):
        raise ValueError("Cross-split endpoint")
    if set(f["source_family_id"] for f in functions.values()) & {f["source_family_id"] for f in data["functions"] if f["split"]!="test"}:
        raise ValueError("Cross-split family")
    meta={"dataset_sha256":lock["dataset_sha256"],"seed":lock["seed"],"split":"test",
          "python":lock["python"],"apted":lock["apted"],"machine":platform.machine(),
          "platform":platform.platform(),"pair_ids_sha256":digest([p["id"] for p in pairs])}
    return functions,pairs,meta


def validate_rows(rows, pairs, methods):
    expected={p["id"]:pair_fields(p) for p in pairs}
    if set(r["method"] for r in rows)!=set(methods):
        raise ValueError("Missing method")
    result={}
    for m in methods:
        subset=sorted((r for r in rows if r["method"]==m),key=lambda r:r["id"])
        if len(subset)!=len(expected) or {r["id"] for r in subset}!=set(expected):
            raise ValueError("Missing/duplicate pairs")
        for r in subset:
            if {k:r[k] for k in expected[r["id"]]}!=expected[r["id"]]:
                raise ValueError("Label or metadata mismatch")
            if valid_row(r) and m!="JPlag":
                if r["score"]!=r["similarity"] or r["score"]!=similarity_from_distance(r["distance"],r["left_size"],r["right_size"]):
                    raise ValueError("AST score mismatch")
        result[m]=subset
    return result


def summarize(by_method,thresholds,functions):
    common=common_ids(by_method)
    out={}
    for method,rows in by_method.items():
        t=thresholds[method]
        source={}
        for kind in sorted({functions[r["left_id"]]["source_kind"]+"|"+functions[r["right_id"]]["source_kind"] for r in rows}):
            ids={r["id"] for r in rows if functions[r["left_id"]]["source_kind"]+"|"+functions[r["right_id"]]["source_kind"]==kind}
            source[kind]=evaluate(rows,t,ids)
        out[method]={"threshold":t,"eligible_cohort":evaluate(rows,t),
                     "common_cohort":evaluate(rows,t,common),"source_strata":source,
                     "hard_negative_cohort":evaluate(rows,t,{r["id"] for r in rows if r["hard_negative"]})}
    return out,common


def run():
    if OUTPUT.exists():
        raise FileExistsError("Official result already exists; never overwrite")
    lock,data=verify()
    functions,pairs,meta=test_split(lock,data)
    # Override only the loader in these two runner modules for this one process.
    # Their scoring and report code remain byte-identical to the M4 checkpoint.
    def loader(split):
        if split!="test":
            raise ValueError("Official runner accepts only test")
        return functions,pairs,dict(meta)
    started=datetime.now(timezone.utc).isoformat()
    with patch.object(ast_runner,"load_split",loader):
        raw_ast=ast_runner.run("test",workers=4)
    with patch.object(jplag,"load_split",loader):
        raw_jplag=jplag.run("test")
    by=validate_rows(raw_ast["rows"]+raw_jplag["rows"],pairs,METHODS)
    summary,common=summarize(by,lock["thresholds"],functions)
    result={"metadata":{**meta,"schema":"official-v1","started_utc":started,
                        "finished_utc":datetime.now(timezone.utc).isoformat(),
                        "dataset_schema":data["schema"],"lock_sha256":LOCK_SHA,
                        "locked_code_commit":lock["code_commit"],"runner_commit":git("rev-parse","HEAD"),
                        "runner_sha256":file_sha(Path(__file__)),"pair_count":len(pairs),
                        "positive_count":87,"negative_count":87,
                        "family_count":len({f["source_family_id"] for f in functions.values()}),
                        "function_count":len(functions),"stable_score_sha256":digest(stable_rows(by))},
            "lock":lock,"run_metadata":{"AST":raw_ast["metadata"],"JPlag":raw_jplag["metadata"]},
            "common_pairs":len(common),"common_ids_sha256":digest(sorted(common)),
            "metrics":summary,"rows":by,"jplag_log":raw_jplag["tool_log"]}
    # exclusive create; do not overwrite an existing official result.
    with OUTPUT.open("x",encoding="utf-8",newline="\n") as f:
        json.dump(result,f,ensure_ascii=True,sort_keys=True,indent=2,allow_nan=False)
        f.write("\n")
    print("Common pairs",len(common))
    for m,x in summary.items():
        print(m,{k:x["eligible_cohort"][k] for k in ("eligible","tp","fp","fn","tn","precision","recall","f1","fpr")})
    print("Official SHA256",file_sha(OUTPUT))


if __name__=="__main__":
    run()
