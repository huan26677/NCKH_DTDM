"""Demonstrate R1-R3 with APTED, or compare two files without executing them."""
import argparse
import json
from dataclasses import asdict
from importlib.metadata import version
from pathlib import Path
import platform

from ast_clone.normalizer import compare_normalized_sources, RULE_SCHEMA, NormalizationError
from ast_clone.rules import RULE_ORDER
from ast_clone.tree import SCHEMA
from examples.compare_baseline import read_source

CASES = (
    ("R1", "def f(x):\n    if not x:\n        return 0\n    else:\n        return 1",
     "def f(x):\n    if x:\n        return 1\n    else:\n        return 0"),
    ("R2", "def f(a,b):\n    if a:\n        if b:\n            return 1\n    return 0",
     "def f(a,b):\n    if a and b:\n        return 1\n    return 0"),
    ("R3", "def f(x):\n    if x:\n        return 1\n    return 0",
     "def f(x):\n    if x:\n        return 1\n    else:\n        return 0"),
)


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("left", nargs="?", type=Path)
    p.add_argument("right", nargs="?", type=Path)
    p.add_argument("--left-function")
    p.add_argument("--right-function")
    p.add_argument("--rules", nargs="*", choices=RULE_ORDER, default=None,
                   help="Omit for each isolated demo rule (or full on files); use --rules alone for baseline")
    p.add_argument("--json", action="store_true")
    args = p.parse_args(argv)
    if (args.left is None) != (args.right is None):
        p.error("Provide both files or neither")
    if args.left is None and (args.left_function or args.right_function):
        p.error("Function selection requires two files")
    rows = []
    try:
        cases = CASES if args.left is None else (
            ("input", read_source(args.left), read_source(args.right)),)
        for name, a, b in cases:
            # Built-in default isolates each rule; explicit --rules always overrides.
            rules = args.rules if args.rules is not None else (
                (name,) if args.left is None else RULE_ORDER)
            result = compare_normalized_sources(a, b, rules, args.left_function, args.right_function)
            rows.append({
                "case": name,
                "rules": result.left.enabled_rules,
                "baseline": asdict(result.baseline),
                "normalized": asdict(result.normalized),
                "left": {"function": result.left.function.name, "passes": result.left.passes,
                         "events": [asdict(e) for e in result.left.events]},
                "right": {"function": result.right.function.name, "passes": result.right.passes,
                          "events": [asdict(e) for e in result.right.events]},
            })
    except (OSError, UnicodeError, ValueError, TypeError, SyntaxError,
            RecursionError, NormalizationError) as exc:
        p.exit(2, f"Comparison error: {exc}\n")
    metadata = {"python": platform.python_version(), "apted": version("apted"),
                "tree_schema": SCHEMA, "rule_schema": RULE_SCHEMA, "cost": "unit",
                "similarity": "1-d/(n+m-1)"}
    if args.json:
        print(json.dumps({"metadata": metadata, "results": rows}, ensure_ascii=True, indent=2))
    else:
        print(f"Python {metadata['python']} | APTED {metadata['apted']} | {SCHEMA} | {RULE_SCHEMA}")
        for row in rows:
            base, norm = row["baseline"], row["normalized"]
            print(f"{row['case']} [{','.join(row['rules']) or 'OFF'}]: "
                  f"TED {base['distance']} -> {norm['distance']}; "
                  f"similarity {base['similarity']:.6f} -> {norm['similarity']:.6f}")
            for side in ("left", "right"):
                for event in row[side]["events"]:
                    if event["status"] != "already_canonical":
                        print(f"  {side} pass={event['pass_index']} {event['node_path']} "
                              f"{event['rule']} {event['status']} {event['reason']}")
        print("Structural similarity only; not a plagiarism verdict.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
