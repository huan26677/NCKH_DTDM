"""Frozen M3 manifest access for M4. Only development splits are scored."""
import hashlib
import json
from pathlib import Path
import platform
from importlib.metadata import version

ROOT = Path(__file__).resolve().parents[1]
MANIFEST = ROOT / "data" / "manifest.json"
DATA_SHA = "b2d332d2be2aad13b93321ab8d9a18efbf886b65753e94ef3149185a9e81e36a"
RESULTS = ROOT / "results" / "m4"


def digest(value):
    return hashlib.sha256(json.dumps(value, sort_keys=True, ensure_ascii=True,
                                     separators=(",", ":")).encode("utf-8")).hexdigest()


def load_split(split="validation"):
    if split not in ("train", "validation"):
        raise ValueError("M4 cannot score test; M5 requires the frozen protocol")
    data = json.loads(MANIFEST.read_text(encoding="utf-8"))
    if digest(data) != DATA_SHA or data["stage"] != "split":
        raise ValueError("Manifest changed since M3")
    functions = {f["id"]: f for f in data["functions"] if f["split"] == split}
    pairs = sorted((p for p in data["pairs"] if p["split"] == split), key=lambda p: p["id"])
    if any(p["left_id"] not in functions or p["right_id"] not in functions for p in pairs):
        raise ValueError("Cross-split pair")
    return functions, pairs, {"dataset_sha256": DATA_SHA, "seed": data["seed"], "split": split,
                              "python": platform.python_version(), "apted": version("apted"),
                              "machine": platform.machine(), "platform": platform.platform(),
                              "pair_ids_sha256": digest([p["id"] for p in pairs])}


def pair_fields(p):
    return {k: p[k] for k in ("id", "left_id", "right_id", "label", "transformation", "split", "hard_negative")}


def write(path, data):
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8", newline="\n") as f:
        json.dump(data, f, indent=2, sort_keys=True, ensure_ascii=True, allow_nan=False)
        f.write("\n")
