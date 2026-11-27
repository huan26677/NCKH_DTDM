"""Rebuild all pairs after assigning source families, then validate and persist."""
from __future__ import annotations

import argparse
import json
from pathlib import Path
from experiments.dataset import make_dataset
from experiments.generate_pairs import build_positive_pool, write_json
from experiments.validate_dataset import MANIFEST, validate


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--output",type=Path,default=MANIFEST)
    args=p.parse_args()
    trusted=build_positive_pool()
    data=make_dataset(True,trusted)
    stats=validate(data,trusted)
    write_json(args.output,data)
    print("PASS: source-family 60/20/20, pairs regenerated within split")
    print(json.dumps(stats,indent=2,ensure_ascii=True))
    print("Negative endpoint fallbacks:",data["negative_endpoint_fallbacks"])

if __name__=="__main__":
    main()
