import unittest
from copy import deepcopy

from experiments.dataset import make_dataset, assign_families
from experiments.generate_pairs import build_positive_pool
from experiments.validate_dataset import validate


class DatasetSplitTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.pool = build_positive_pool()
        cls.data = make_dataset(True,cls.pool)

    def test_counts_and_integrity(self):
        stats = validate(self.data,self.pool)
        self.assertEqual([stats[s]["families"] for s in ("train","validation","test")], [18,6,6])
        self.assertEqual(sum(s["originals"] for s in stats.values()),152)
        self.assertGreaterEqual(sum(s["positive"] for s in stats.values()),250)
        self.assertGreaterEqual(sum(s["negative"] for s in stats.values()),250)
        self.assertEqual(sum(s["original_sources"].get("cpython-3.14.7",0) for s in stats.values()),8)

    def test_reproducible_split(self):
        self.assertEqual(assign_families(self.pool["functions"],self.pool["seed"]),self.data["family_assignment"])
        self.assertEqual(make_dataset(True,self.pool),self.data)

    def test_families_do_not_cross(self):
        seen={}
        for f in self.data["functions"]:
            self.assertEqual(seen.setdefault(f["source_family_id"],f["split"]),f["split"])

    def test_reject_cross_split_pair(self):
        d=deepcopy(self.data)
        d["pairs"][0]["split"]="test" if d["pairs"][0]["split"]!="test" else "train"
        with self.assertRaises(ValueError):
            validate(d,self.pool)

    def test_reject_wrong_family_assignment(self):
        d=deepcopy(self.data)
        family=next(iter(d["family_assignment"]))
        d["family_assignment"][family]="test" if d["family_assignment"][family]!="test" else "train"
        with self.assertRaises(ValueError):
            validate(d,self.pool)

    def test_reject_duplicate_pair(self):
        d=deepcopy(self.data)
        d["pairs"].append(d["pairs"][0])
        with self.assertRaises(ValueError):
            validate(d,self.pool)

    def test_reject_bad_witness(self):
        d=deepcopy(self.data)
        p=next(p for p in d["pairs"] if p["label"]==0)
        p["verification"]["witness"]["left_result"]=p["verification"]["witness"]["right_result"]
        with self.assertRaises(ValueError):
            validate(d,self.pool)

    def test_reject_changed_source(self):
        d=deepcopy(self.data)
        d["functions"][0]["source"]="raise RuntimeError('must never execute')"
        with self.assertRaises(ValueError):
            validate(d,self.pool)

    def test_reject_missing_positive(self):
        d=deepcopy(self.data)
        d["pairs"].remove(next(p for p in d["pairs"] if p["label"]==1))
        with self.assertRaises(ValueError):
            validate(d,self.pool)
