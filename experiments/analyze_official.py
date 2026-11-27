"""M5-02/03 descriptive analysis from immutable official results."""
from __future__ import annotations
import csv
import json
from collections import Counter
from experiments.run_official import OUTPUT, ROOT, file_sha, LOCK_SHA
from experiments.evaluation_data import MANIFEST, digest, write
from experiments.select_thresholds import METHODS
from experiments.metrics import valid_row

RESULTS=ROOT/"results"


def load():
    d=json.loads(OUTPUT.read_text(encoding="utf-8"))
    manifest=json.loads(MANIFEST.read_text(encoding="utf-8"))
    if d["metadata"]["lock_sha256"]!=LOCK_SHA or digest(manifest)!=d["metadata"]["dataset_sha256"]:
        raise ValueError("Official source mismatch")
    return d,{f["id"]:f for f in manifest["functions"]},{p["id"]:p for p in manifest["pairs"]}


def export_ablation(d):
    out=[]
    for m in METHODS:
        for cohort in ("eligible_cohort","common_cohort"):
            x=d["metrics"][m]
            y=x[cohort]
            row={"method":m,"cohort":cohort,"threshold":x["threshold"],
                 **{k:y[k] for k in ("total","eligible","missing","missing_positive","missing_negative","coverage","tp","fp","fn","tn","precision","recall","f1","fpr")}}
            for rule,g in y["recall_by_rule"].items():
                row.update({rule+"_"+k:g[k] for k in ("total","eligible","tp","recall")})
            out.append(row)
    with (RESULTS/"ablation.csv").open("x",encoding="utf-8",newline="") as f:
        w=csv.DictWriter(f,fieldnames=list(out[0]));w.writeheader();w.writerows(out)
    contrasts=[]
    for a,b in [("Full","AST"),("R1","AST"),("R2","AST"),("R3","AST"),("Full","No_R1"),("Full","No_R2"),("Full","No_R3"),("Full","JPlag")]:
        x,y=(d["metrics"][m]["common_cohort"] for m in (a,b))
        contrasts.append({"method":a,"reference":b,"common_pairs":d["common_pairs"],
                          **{k+"_delta":None if x[k] is None or y[k] is None else x[k]-y[k] for k in ("precision","recall","f1","fpr","tp","fp","fn","tn")}})
    with (RESULTS/"ablation_contrasts.csv").open("x",encoding="utf-8",newline="") as f:
        w=csv.DictWriter(f,fieldnames=list(contrasts[0]));w.writeheader();w.writerows(contrasts)
    print("Contrasts",contrasts)


def collect_errors(d,functions,pairs):
    errors=[]
    for m in METHODS:
        t=d["metrics"][m]["threshold"]
        for r in d["rows"][m]:
            if not valid_row(r):
                kind="missing"
            else:
                pred=int(r["score"]>=t)
                if pred==r["label"]:
                    continue
                kind="FP" if pred else "FN"
            a,b=(functions[r[k]] for k in ("left_id","right_id"))
            p=pairs[r["id"]]
            errors.append({"method":m,"kind":kind,"id":r["id"],"label":r["label"],"threshold":t,
                           "score":r["score"],"transformation":r["transformation"],"hard_negative":r["hard_negative"],
                           "left_id":a["id"],"right_id":b["id"],"left_contract":a["contract"],"right_contract":b["contract"],
                           "left_source_kind":a["source_kind"],"right_source_kind":b["source_kind"],
                           "left_source":a["source"],"right_source":b["source"],
                           "witness":p["verification"].get("witness"),"distance":r.get("distance"),
                           "reason":r.get("reason"),"rule_logs":r.get("logs")})
    print("Error counts",dict(Counter((r["method"],r["kind"]) for r in errors)))
    return errors


def export_errors(d,functions,pairs):
    errors=collect_errors(d,functions,pairs)
    path=RESULTS/"error_cases.json"
    if path.exists():
        raise FileExistsError(path)
    write(path,{"official_sha256":file_sha(OUTPUT),"cases":errors})
    for m in ("AST","Full","JPlag"):
        for kind in ("FP","FN","missing"):
            sample=next((r for r in errors if r["method"]==m and r["kind"]==kind),None)
            if sample:
                print(json.dumps({k:v for k,v in sample.items() if k!="rule_logs"},ensure_ascii=True))


if __name__=="__main__":
    import argparse
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("action",choices=("ablation","errors"))
    a=p.parse_args()
    d,f,pairs=load()
    if a.action=="ablation":
        export_ablation(d)
    else:
        export_errors(d,f,pairs)
