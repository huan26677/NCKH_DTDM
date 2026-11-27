"""Classification metrics; undefined denominators are reported as None."""
from collections import Counter
import math
from statistics import mean, median


def divide(n,d):
    return n/d if d else None


def valid_row(row):
    if type(row["label"]) is not int or row["label"] not in (0,1):
        raise ValueError("Invalid label")
    value=row["score"]
    if row["status"]=="ok":
        if type(value) not in (int,float) or not math.isfinite(value) or not 0<=value<=1:
            raise ValueError("Invalid similarity")
        return True
    if row["status"] not in ("missing","error") or value is not None:
        raise ValueError("Invalid missing row")
    return False


def evaluate(rows, threshold, subset=None):
    if not math.isfinite(threshold):
        raise ValueError("Nonfinite threshold")
    if subset is not None:
        rows=[r for r in rows if r["id"] in subset]
    seen=set()
    counts=Counter()
    missing=Counter()
    groups={r:Counter() for r in ("R1","R2","R3")}
    timing=[]
    for row in rows:
        if row["id"] in seen:
            raise ValueError("Duplicate pair")
        seen.add(row["id"])
        valid=valid_row(row)
        label=row["label"]
        rules=row["transformation"].split("+") if label==1 else []
        for r in groups:
            if r in rules:
                groups[r]["total"]+=1
        if not valid:
            missing[label]+=1
            continue
        predicted=int(row["score"]>=threshold)
        counts[(label,predicted)]+=1
        for r in groups:
            if r in rules:
                groups[r]["eligible"]+=1
                groups[r]["tp"]+=predicted
        if "elapsed_ms" in row:
            timing.append(row["elapsed_ms"])
    tp,fp,fn,tn=(counts[k] for k in ((1,1),(0,1),(1,0),(0,0)))
    n=tp+fp+fn+tn
    return {"total":len(rows),"eligible":n,"missing":len(rows)-n,
            "missing_positive":missing[1],"missing_negative":missing[0],
            "coverage":divide(n,len(rows)),"tp":tp,"fp":fp,"fn":fn,"tn":tn,
            "precision":divide(tp,tp+fp),"recall":divide(tp,tp+fn),
            "f1":divide(2*tp,2*tp+fp+fn),"fpr":divide(fp,fp+tn),
            "recall_by_rule":{k:{"total":v["total"],"eligible":v["eligible"],
                                 "tp":v["tp"],"recall":divide(v["tp"],v["eligible"])}
                              for k,v in groups.items()},
            "timing_ms":{"measured_pairs":len(timing),"sum":sum(timing) if timing else None,
                         "mean":mean(timing) if timing else None,"median":median(timing) if timing else None}}


def common_ids(method_rows):
    return set.intersection(*({r["id"] for r in rows if valid_row(r)}
                              for rows in method_rows.values()))
