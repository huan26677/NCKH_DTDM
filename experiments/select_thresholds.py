"""Calibrate strictly on validation and persist reproducible threshold lock."""
import argparse
from fractions import Fraction
import hashlib
import json
import math
from pathlib import Path
import subprocess

from experiments.evaluation_data import ROOT, RESULTS, digest, load_split, pair_fields, write
from experiments.metrics import common_ids, evaluate, valid_row
from experiments.run_ast_variants import CONFIGS
from experiments.run_jplag import JAR_SHA, MIN_TOKENS, VERSION
from ast_clone.matcher import similarity_from_distance
from ast_clone.normalizer import RULE_SCHEMA
from ast_clone.tree import SCHEMA

METHODS=tuple(CONFIGS)+("JPlag",)
PROTOCOL="validation-max-f1-then-min-fpr-then-max-threshold-v1"
LOCKED_FILES=("ast_clone/parser.py","ast_clone/baseline.py","ast_clone/tree.py",
              "ast_clone/matcher.py","ast_clone/rules.py","ast_clone/normalizer.py",
              "experiments/evaluation_data.py","experiments/run_ast_variants.py",
              "experiments/run_jplag.py","experiments/metrics.py",
              "experiments/select_thresholds.py")


def select(rows):
    if not rows or any(r["split"]!="validation" for r in rows):
        raise ValueError("Threshold selection requires validation only")
    eligible=[r for r in rows if valid_row(r)]
    if {r["label"] for r in eligible}!={0,1}:
        return None
    # All distinct decision sets under score >= t, plus an all-negative sentinel.
    candidates=sorted({0.,1.,math.nextafter(1.,math.inf),*(r["score"] for r in eligible)})
    def rank(threshold):
        m=evaluate(rows,threshold)
        tp,fp,fn,tn=(m[k] for k in ("tp","fp","fn","tn"))
        return (Fraction(2*tp,2*tp+fp+fn),-Fraction(fp,fp+tn),threshold)
    return max(candidates,key=rank)


def load_results(directory):
    _,pairs,meta=load_split("validation")
    expected={p["id"]:pair_fields(p) for p in pairs}
    artifacts={}
    by_method={}
    for name,methods in (("ast_validation.json",tuple(CONFIGS)),("jplag_validation.json",("JPlag",))):
        data=json.loads((directory/name).read_text(encoding="utf-8"))
        md=data["metadata"]
        for k in ("dataset_sha256","seed","split","python","apted","pair_ids_sha256"):
            if md[k]!=meta[k]:
                raise ValueError("Metadata mismatch: "+k)
        if name.startswith("ast"):
            if md["tree_schema"]!=SCHEMA or md["rule_schema"]!=RULE_SCHEMA or md["cost"]!="unit" or md["formula"]!="1-d/(n+m-1)" or md["configurations"]!={k:list(v) for k,v in CONFIGS.items()}:
                raise ValueError("AST configuration mismatch")
        elif md["jplag_version"]!=VERSION or md["jar_sha256"]!=JAR_SHA or md["min_tokens"]!=MIN_TOKENS or md["similarity_metric"]!="AVG" or md["language"]!="python3" or md["report_cutoff"]!=0 or md["report_limit"]!=-1 or md["clustering"] is not False:
            raise ValueError("JPlag configuration mismatch")
        if set(r["method"] for r in data["rows"])!=set(methods):
            raise ValueError("Method mismatch")
        for method in methods:
            rows=sorted((r for r in data["rows"] if r["method"]==method),key=lambda r:r["id"])
            if len(rows)!=len(expected) or {r["id"] for r in rows}!=set(expected):
                raise ValueError("Missing or duplicate pair")
            for r in rows:
                if {k:r[k] for k in expected[r["id"]]}!=expected[r["id"]]:
                    raise ValueError("Pair/label mismatch")
                if valid_row(r) and method!="JPlag":
                    if r["score"]!=r["similarity"] or r["score"]!=similarity_from_distance(r["distance"],r["left_size"],r["right_size"]):
                        raise ValueError("AST score mismatch")
            by_method[method]=rows
        artifacts[name]=md
    return by_method,meta,artifacts


def stable_rows(by_method):
    ignored={"parse_ms","prepare_ms","apted_ms","elapsed_ms"}
    return {method:[{k:v for k,v in r.items() if k not in ignored}
                    for r in rows] for method,rows in by_method.items()}


def calibrate(directory):
    methods,meta,artifacts=load_results(directory)
    common=common_ids(methods)
    thresholds={method:select(methods[method]) for method in METHODS}
    metrics={method:{"threshold":thresholds[method],
                      "eligible_cohort":evaluate(methods[method],thresholds[method]) if thresholds[method] is not None else None,
                      "common_cohort":evaluate(methods[method],thresholds[method],common) if thresholds[method] is not None else None}
             for method in METHODS}
    return {"metadata":meta,"protocol":PROTOCOL,
            "thresholds":thresholds,"metrics":metrics,"common_pairs":len(common),
            "common_ids_sha256":digest(sorted(common)),
            "stable_score_sha256":digest(stable_rows(methods)),
            "run_metadata":artifacts}


def make_lock(summary):
    return {"schema":"m4-lock-v1","protocol":summary["protocol"],
            "selection_split":"validation","prediction":"score >= threshold",
            "zero_denominator":"null","tie_break":["max F1","min FPR","max threshold"],
            "comparison_policy":"own eligible calibration; report both own and all-method common cohorts",
            "thresholds":summary["thresholds"],
            "dataset_sha256":summary["metadata"]["dataset_sha256"],
            "seed":summary["metadata"]["seed"],
            "validation_pair_ids_sha256":summary["metadata"]["pair_ids_sha256"],
            "validation_score_sha256":summary["stable_score_sha256"],
            "python":summary["metadata"]["python"],"apted":summary["metadata"]["apted"],
            "tree_schema":SCHEMA,"rule_schema":RULE_SCHEMA,"cost":"unit","formula":"1-d/(n+m-1)",
            "ast_configurations":CONFIGS,
            "jplag":{"version":VERSION,"jar_sha256":JAR_SHA,"java":summary["run_metadata"]["jplag_validation.json"].get("java"),
                     "language":"python3","min_tokens":MIN_TOKENS,"metric":"AVG","report_cutoff":0,
                     "report_limit":-1,"clustering":False},
            "code_commit":subprocess.check_output(["git","rev-parse","HEAD"],cwd=ROOT,text=True).strip(),
            "code_sha256":{p:hashlib.sha256((ROOT/p).read_bytes()).hexdigest() for p in LOCKED_FILES},
            "test_protocol":"M5 only after verifying data/code/env hashes; no threshold/config retuning; null scores excluded and coverage reported; report own and common eligible cohorts. Separate uncached timing benchmark."}


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input",type=Path,default=RESULTS)
    parser.add_argument("--output",type=Path,default=RESULTS/"validation_metrics.json")
    parser.add_argument("--lock",type=Path)
    args=parser.parse_args()
    summary=calibrate(args.input)
    write(args.output,summary)
    if args.lock:
        lock=make_lock(summary)
        if args.lock.exists():
            old=json.loads(args.lock.read_text(encoding="utf-8"))
            if digest(old)!=digest(lock):
                raise ValueError("Refusing to overwrite existing threshold lock")
        else:
            write(args.lock,lock)
    print("Common eligible pairs:",summary["common_pairs"])
    for method,result in summary["metrics"].items():
        m=result["eligible_cohort"]
        print(method, "threshold",result["threshold"], "metrics", None if m is None else
              {k:m[k] for k in ("eligible","tp","fp","fn","tn","precision","recall","f1","fpr")})
    print("Stable score SHA256:",summary["stable_score_sha256"])

if __name__=="__main__":
    main()
