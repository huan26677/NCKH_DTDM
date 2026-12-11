"""Post-review experiments, separate from the frozen M5 results.

Run from repo root with Python 3.14.7/APTED 1.0.3 and pinned JPlag/Java.
External code is retrieved as text, parsed and compared, never executed.
"""
import argparse
import ast
from dataclasses import asdict
from datetime import datetime, timezone
import hashlib
import json
from pathlib import Path
import re
import subprocess
import sys
import tempfile
from unittest.mock import patch
from urllib.request import urlopen
import zipfile

from ast_clone.normalizer import compare_normalized_sources
from experiments import run_jplag as j
from experiments.evaluation_data import load_split
from experiments.run_official import verify, test_split
from experiments.metrics import evaluate
from experiments.select_thresholds import select

EXTERNAL_REV = "4257f44b0ff1181dedaedee6a447e133219fcebf"
EXTERNAL_BASE = f"https://raw.githubusercontent.com/jkoppel/QuixBugs/{EXTERNAL_REV}/"


def compare(a, b, name):
    c = compare_normalized_sources(a, b, left_name=name, right_name=name)
    return {"raw": asdict(c.baseline), "full": asdict(c.normalized),
            "applied": sum(e.status == "applied" for e in c.left.events + c.right.events)}


def demos():
    a = "def total(n):\n    s = 0\n    for i in range(n):\n        s += i\n    return s\n"
    b = "def total(n):\n    s = 0\n    i = 0\n    while i < n:\n        s += i\n        i += 1\n    return s\n"
    c = "def subtotal(n):\n    s = 0\n    for i in range(n):\n        s += i\n    return s\ndef total(n):\n    return subtotal(n)\n"
    binary = ("def search(a, x):\n    lo, hi = 0, len(a)-1\n    while lo <= hi:\n"
              "        mid = (lo+hi)//2\n        if a[mid] == x:\n            return mid\n"
              "        if a[mid] < x:\n            lo = mid+1\n        else:\n"
              "            hi = mid-1\n    return -1\n")
    return {key: {"left_source": l, "right_source": r, "selected_function": n,
                  **compare(l, r, n)} for key, l, r, n in (
        ("for_while", a, b, "total"), ("split_function", a, c, "total"),
        ("binary_search_identical", binary, binary, "search"))}


def default_jplag(split, lock, data):
    funcs, pairs, _ = load_split(split) if split == "validation" else test_split(lock, data)
    with tempfile.TemporaryDirectory(prefix="review_jplag_") as d:
        root = Path(d)
        ids = {key: f"s{i:04d}" for i, key in enumerate(sorted(funcs))}
        for key, name in ids.items():
            folder = root / "submissions" / name
            folder.mkdir(parents=True)
            (folder / "main.py").write_text(funcs[key]["source"].rstrip()+"\n", encoding="utf-8", newline="\n")
        report = root / "report"
        # Omit -t to observe the actual language default.
        cmd = ["java", "-jar", str(j.JAR.resolve()), "-l", "python3", "-m", "0",
               "-n", "-1", "--cluster-skip", "-r", str(report), str(root/"submissions")]
        p = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="replace",
                           timeout=180, check=True)
        if re.search(r"(?mi)^line \d+:\d+ |\[ERROR\]|token recognition error", p.stdout+"\n"+p.stderr):
            raise ValueError("JPlag parser diagnostic")
        with zipfile.ZipFile(report.with_suffix(".zip")) as z:
            overview = json.loads(z.read("overview.json"))
        default = overview["match_sensitivity"]
        with patch.object(j, "MIN_TOKENS", default):
            rows, meta = j.read_report(report.with_suffix(".zip"), pairs, ids)
        return {"min_tokens": default, "submission_count": len(ids),
                "report": meta, "rows": rows}


def first_fn(text, name):
    node = next(n for n in ast.parse(text).body if isinstance(n, ast.FunctionDef) and n.name == name)
    return ast.get_source_segment(text, node)+"\n"


def alternate(text, name):
    for n in ast.parse(text).body:
        if isinstance(n, ast.Expr) and isinstance(n.value, ast.Constant) and isinstance(n.value.value, str):
            try:
                return first_fn(n.value.value, name)
            except (StopIteration, SyntaxError):
                continue
    raise ValueError(name)


def fetch(folder, name):
    url = EXTERNAL_BASE + f"{folder}/{name}.py"
    with urlopen(url, timeout=20) as f:
        raw = f.read()
    return raw.decode("utf-8-sig"), url, hashlib.sha256(raw).hexdigest()


def external(lock):
    rows = []
    for name in ("get_factors", "max_sublist_sum", "pascal", "quicksort"):
        text, url, sha = fetch("correct_python_programs", name)
        correct = first_fn(text, name)
        if name != "pascal":
            alt = alternate(text, name)
            rows.append({"id": name+"-alt", "label": 1, "status": "ok",
                         "transformation": "external_alternative", "source_urls": [url, url],
                         "source_sha256": [sha, sha], **compare(correct, alt, name)})
        bad, u, h = fetch("python_programs", name)
        rows.append({"id": name+"-bugfix", "label": 0, "status": "ok",
                     "transformation": "none", "source_urls": [u, url],
                     "source_sha256": [h, sha], **compare(first_fn(bad, name), correct, name)})
    metrics = {m: evaluate([{**r, "score": r[k]["similarity"]} for r in rows], lock["thresholds"][m])
               for m, k in (("AST", "raw"), ("Full", "full"))}
    return {"source": "QuixBugs", "revision": EXTERNAL_REV, "rows": rows,
            "label_scope": "Exploratory behavioral labels by reading existing alternatives and buggy/fixed pairs; not student submissions, not independent plagiarism labels; no external code execution.",
            "metrics": metrics}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    if args.output.exists():
        raise FileExistsError("Choose a new supplementary output path")
    lock, data = verify()
    out = {"schema": "review-supplement-v1", "date_utc": datetime.now(timezone.utc).isoformat(),
           "code_commit": subprocess.check_output(["git", "rev-parse", "HEAD"], text=True).strip(),
           "thresholds": lock["thresholds"], "demos": demos()}
    print("Demos completed", flush=True)
    v = default_jplag("validation", lock, data)
    t = select(v["rows"])
    te = default_jplag("test", lock, data)
    assert v["min_tokens"] == te["min_tokens"]
    out["jplag_default"] = {"threshold_validation_only": t, "validation": v, "test": te,
                           "validation_metrics": evaluate(v["rows"], t) if t is not None else None,
                           "test_metrics": evaluate(te["rows"], t) if t is not None else None}
    print("Default JPlag", v["min_tokens"], "validation", out["jplag_default"]["validation_metrics"]["eligible"],
          "test", out["jplag_default"]["test_metrics"]["eligible"], flush=True)
    out["external"] = external(lock)
    print("External F1", {k: v["f1"] for k, v in out["external"]["metrics"].items()}, flush=True)
    case = subprocess.run([sys.executable, "-m", "unittest", "discover", "-s", "tests",
                           "-p", "test_behavior.py", "-k", "test_r2_calls_truth_and_short_circuit", "-v"],
                          capture_output=True, text=True, check=True)
    out["test_r2"] = {"returncode": case.returncode, "output": case.stdout + case.stderr}
    with args.output.open("x", encoding="utf-8", newline="\n") as f:
        json.dump(out, f, indent=2, ensure_ascii=True, allow_nan=False)
        f.write("\n")
    print("Saved", args.output, flush=True)


if __name__ == "__main__":
    main()
