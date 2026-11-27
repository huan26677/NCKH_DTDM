"""Run from repository root: python -m examples.compare_baseline"""
import argparse
from dataclasses import asdict
from importlib.metadata import version
import io
import json
from pathlib import Path
import platform
import tokenize

from ast_clone.baseline import compare_sources, MAX_SOURCE_BYTES
from ast_clone.tree import SCHEMA

A = """def classify(x):
    if x > 0:
        return 1
    return 0
"""
B = """def classify(x):
    if x > 0:
        return 1
    else:
        return 0
"""
C = """def classify(x):
    return x > 0
"""


def read_source(path: Path) -> str:
    with path.open("rb") as handle:
        raw = handle.read(MAX_SOURCE_BYTES + 1)
    if len(raw) > MAX_SOURCE_BYTES:
        raise ValueError("Source file exceeds 256 KiB limit")
    encoding, _ = tokenize.detect_encoding(io.BytesIO(raw).readline)
    return raw.decode(encoding)


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description="Compare Python functions via raw AST and APTED; no code execution")
    parser.add_argument("left", nargs="?", type=Path)
    parser.add_argument("right", nargs="?", type=Path)
    parser.add_argument("--left-function")
    parser.add_argument("--right-function")
    parser.add_argument("--json", action="store_true", help="Machine-readable output")
    args = parser.parse_args(argv)
    if (args.left is None) != (args.right is None):
        parser.error("Provide both Python files or neither for the built-in demo")
    if args.left is None and (args.left_function or args.right_function):
        parser.error("Function selection requires two files")
    metadata = {"python": platform.python_version(), "apted": version("apted"),
                "schema": SCHEMA, "cost": "unit", "similarity": "1-d/(n+m-1)",
                "normalization_rules": []}
    try:
        cases = [("identical A/A", A, A), ("early return / else A/B", A, B),
                 ("different structure A/C", A, C)]
        if args.left is not None:
            cases = [("input pair", read_source(args.left), read_source(args.right))]
        results = [{"case": label, **asdict(compare_sources(left, right,
                     args.left_function, args.right_function))}
                   for label, left, right in cases]
    except (OSError, SyntaxError, UnicodeError, ValueError, TypeError, RecursionError) as exc:
        parser.exit(2, f"Input error: {exc}\n")
    if args.json:
        print(json.dumps({"metadata": metadata, "results": results}, ensure_ascii=True, indent=2))
    else:
        print(f"Python {metadata['python']} | APTED {metadata['apted']} | {SCHEMA} | rules: OFF")
        for row in results:
            m = row["match"]
            print(f"{row['case']}: {row['left_name']} / {row['right_name']} | "
                  f"nodes={m['left_size']}/{m['right_size']} | TED={m['distance']} | "
                  f"similarity={m['similarity']:.6f}")
        print("Structural similarity only; not a plagiarism verdict.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
