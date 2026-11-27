"""Compare two holdout result files; timings and run metadata may vary."""
import argparse
import json
from pathlib import Path

from experiments.evaluation_data import digest
from experiments.select_thresholds import stable_rows


def comparable(d):
    metrics={}
    for method,x in d["metrics"].items():
        def remove_timing(v):
            return {k:a for k,a in v.items() if k!="timing_ms"}
        metrics[method]={
            "threshold":x["threshold"],
            "eligible_cohort":remove_timing(x["eligible_cohort"]),
            "common_cohort":remove_timing(x["common_cohort"]),
            "source_strata":{k:remove_timing(v) for k,v in x["source_strata"].items()},
            "hard_negative_cohort":remove_timing(x["hard_negative_cohort"]),
        }
    fingerprint=digest(stable_rows(d["rows"]))
    if fingerprint!=d["metadata"]["stable_score_sha256"]:
        raise ValueError("Invalid score fingerprint")
    return {"lock":d["lock"],"data":d["metadata"]["dataset_sha256"],
            "pairs":d["metadata"]["pair_ids_sha256"],"common":d["common_ids_sha256"],
            "fingerprint":fingerprint,"metrics":metrics}


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("reference",type=Path)
    p.add_argument("repeat",type=Path)
    args=p.parse_args()
    left,right=(json.loads(x.read_text(encoding="utf-8")) for x in (args.reference,args.repeat))
    if comparable(left)!=comparable(right):
        raise SystemExit("FAIL: frozen classification results differ")
    print("PASS: exact score/label/log fingerprint, locked thresholds, coverage and classification metrics")
    print(left["metadata"]["stable_score_sha256"])


if __name__=="__main__":
    main()
