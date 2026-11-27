"""Local JPlag 4.3.0 Python comparator; no source execution or remote analysis."""
import argparse
import hashlib
import json
import math
from pathlib import Path
import re
import subprocess
import tempfile
from time import perf_counter
import zipfile

from experiments.evaluation_data import ROOT, RESULTS, load_split, pair_fields, write

VERSION = "4.3.0"
JAR = ROOT / ".local-tools" / "jplag-4.3.0-jar-with-dependencies.jar"
JAR_SHA = "85925b179d6626f1e2d5ff1ce269e636f33a392a8b66e51cc8cf90a383021049"
DOWNLOAD = "https://github.com/jplag/JPlag/releases/download/v4.3.0/jplag-4.3.0-jar-with-dependencies.jar"
MIN_TOKENS = 3


def read_report(path, pairs, ids):
    """Extract only requested manifest pairs; missing is not a zero score."""
    with zipfile.ZipFile(path) as z:
        overview = json.loads(z.read("overview.json"))
        if overview["jplag_version"] != {"major":4,"minor":3,"patch":0}:
            raise ValueError("Unexpected JPlag version")
        if overview["match_sensitivity"] != MIN_TOKENS or overview["language"] != "Python3 Parser":
            raise ValueError("Unexpected JPlag settings")
        failed = set(overview.get("failed_submission_names",[]))
        mapping = overview["submission_ids_to_comparison_file_name"]
        avg = next(m for m in overview["metrics"] if m["name"]=="AVG")
        scores = {frozenset((r["first_submission"],r["second_submission"])): r["similarity"]
                  for r in avg["topComparisons"]}
        rows = []
        for p in pairs:
            a,b = ids[p["left_id"]],ids[p["right_id"]]
            file = mapping.get(a,{}).get(b) or mapping.get(b,{}).get(a)
            row = {**pair_fields(p),"method":"JPlag","status":"missing","score":None}
            if a in failed or b in failed:
                row["reason"]="failed_submission"
            elif file is None or frozenset((a,b)) not in scores:
                row["reason"]="comparison_not_reported"
            else:
                c = json.loads(z.read(file))
                value = scores[frozenset((a,b))]
                if {c["id1"],c["id2"]} != {a,b} or not isinstance(value,(int,float)) or not math.isfinite(value) or not 0 <= value <= 1:
                    raise ValueError("Invalid comparison")
                if abs(c["similarity"]-value)>1e-12:
                    raise ValueError("Report score mismatch")
                row.update(status="ok",score=value)
            rows.append(row)
        return rows, {"total_comparisons":overview["total_comparisons"],
                      "failed_submissions":sorted(failed),
                      "reported_comparisons":len(scores),"jplag_execution_ms":overview["execution_time"]}


def run(split="validation", jar=JAR, java="java"):
    functions,pairs,metadata=load_split(split)
    metadata.update(jplag_version=VERSION, jar_sha256=JAR_SHA, download_url=DOWNLOAD,
                    language="python3", min_tokens=MIN_TOKENS, similarity_metric="AVG",
                    report_cutoff=0, report_limit=-1, clustering=False,
                    timing_scope="batch JVM + parse + all-pairs comparison + report; not per-pair AST timing")
    rows = []
    log = ""
    try:
        if hashlib.sha256(jar.read_bytes()).hexdigest()!=JAR_SHA:
            raise ValueError("JAR SHA256 mismatch")
        ver=subprocess.run([java,"-version"],capture_output=True,text=True,timeout=15,check=True)
        metadata["java"]=(ver.stdout+ver.stderr).strip()
        if not re.search(r'version "17\.',metadata["java"]):
            raise ValueError("Expected pinned Java major 17")
        with tempfile.TemporaryDirectory(prefix="nckh_jplag_") as temp:
            root=Path(temp)
            submissions=root/"submissions"
            ids={key:f"s{i:04d}" for i,key in enumerate(sorted(functions))}
            for key,name in ids.items():
                folder=submissions/name
                folder.mkdir(parents=True)
                (folder/"main.py").write_text(functions[key]["source"].rstrip()+"\n",encoding="utf-8",newline="\n")
            report=root/"report"
            command=[java,"-jar",str(jar.resolve()),"-l","python3","-t",str(MIN_TOKENS),
                     "-m","0","-n","-1","--cluster-skip","-r",str(report),str(submissions)]
            start=perf_counter()
            result=subprocess.run(command,capture_output=True,text=True,encoding="utf-8",errors="replace",timeout=180)
            metadata["elapsed_ms"]=(perf_counter()-start)*1000
            log=(result.stdout+"\n"+result.stderr).replace(str(root),"<local-temp>")
            metadata["returncode"]=result.returncode
            if result.returncode:
                raise ValueError(f"JPlag exit {result.returncode}")
            # This older parser may recover from errors without flagging a submission.
            # If a raw diagnostic occurs, fail closed rather than accept untrustworthy scores.
            if re.search(r"(?mi)^line \d+:\d+ |\[ERROR\]|token recognition error",log):
                raise ValueError("JPlag parser diagnostic; cannot reliably assign scores")
            rows,report_metadata=read_report(report.with_suffix(".zip"),pairs,ids)
            metadata.update(report_metadata,submission_count=len(ids))
    except (OSError, ValueError, KeyError, zipfile.BadZipFile, subprocess.SubprocessError) as exc:
        metadata["error"]=f"{type(exc).__name__}: {exc}"
        rows=[{**pair_fields(p),"method":"JPlag","status":"missing","score":None,
               "reason":metadata["error"]} for p in pairs]
    metadata["eligible_pairs"]=sum(r["status"]=="ok" for r in rows)
    metadata["missing_pairs"]=len(rows)-metadata["eligible_pairs"]
    print("JPlag",metadata["eligible_pairs"],"/",len(rows),"pairs",metadata.get("error",""),flush=True)
    return {"metadata":metadata,"rows":rows,"tool_log":log}


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--split",choices=("train","validation"),default="validation")
    p.add_argument("--jar",type=Path,default=JAR)
    p.add_argument("--output",type=Path,default=RESULTS/"jplag_validation.json")
    args=p.parse_args()
    write(args.output,run(args.split,args.jar))

if __name__=="__main__":
    main()
