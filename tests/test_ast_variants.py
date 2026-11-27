import unittest
from ast_clone.baseline import compare_sources
from examples.compare_normalized import CASES
from experiments.evaluation_data import load_split
from experiments.run_ast_variants import CONFIGS, score

class AstVariantsTests(unittest.TestCase):
    def test_eight_configs(self):
        self.assertEqual(len(CONFIGS),8)
        self.assertEqual(len({frozenset(v) for v in CONFIGS.values()}),8)

    def test_raw_matches_m1(self):
        _,a,b=CASES[2]
        self.assertEqual(score(a,b,())["distance"],compare_sources(a,b).match.distance)
        self.assertEqual(score(a,b,())["score"],compare_sources(a,b).match.similarity)

    def test_each_rule(self):
        for name,a,b in CASES:
            self.assertEqual(score(a,b,CONFIGS[name])["distance"],0)

    def test_no_test_scoring(self):
        with self.assertRaises(ValueError):
            load_split("test")

    def test_cache_only_identical_ordered_trees(self):
        _,a,b=CASES[2]
        cache={}
        raw=score(a,b,(),cache)
        self.assertFalse(raw["cache_hit"])
        repeated=score(a,b,("R2",),cache)
        self.assertTrue(repeated["cache_hit"])
        self.assertEqual(raw["distance"],repeated["distance"])
        normalized=score(a,b,("R3",),cache)
        self.assertFalse(normalized["cache_hit"])
        self.assertEqual(normalized["distance"],0)
        self.assertEqual(score(a,b,("R3",),cache)["score"],score(a,b,("R3",))["score"])

    def test_validation_pairs(self):
        f,p,m=load_split()
        self.assertEqual(len(p),156)
        self.assertTrue(all(r["split"]=="validation" for r in p))
        self.assertEqual(sum(r["label"] for r in p),78)
