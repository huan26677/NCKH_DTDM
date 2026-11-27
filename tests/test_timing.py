import unittest
from experiments.benchmark_timing import choose_pairs, measure
from examples.compare_normalized import CASES

class TimingTests(unittest.TestCase):
    def test_measure_matches_rule_example(self):
        _,a,b=CASES[2]
        raw=measure(a,b,"AST")
        full=measure(a,b,"Full")
        self.assertGreater(raw["distance"],0)
        self.assertEqual(full["distance"],0)
        for r in (raw,full):
            self.assertAlmostEqual(r["total_ms"],sum(r[k] for k in ("parse_ms","normalize_ms","tree_ms","apted_ms")),places=6)
            self.assertTrue(all(r[k]>=0 for k in ("parse_ms","normalize_ms","tree_ms","apted_ms")))

    def test_size_sampling_is_label_independent(self):
        funcs={str(i):{"source":"def f(x):\n"+"    x=x+1\n"*i+"    return x\n"} for i in range(10)}
        pairs=[{"id":str(i),"left_id":"0","right_id":str(i),"label":i%2} for i in range(1,10)]
        a=choose_pairs(funcs,pairs)
        b=choose_pairs(funcs,[{**p,"label":1-p["label"]} for p in reversed(pairs)])
        self.assertEqual([(s,p["id"],n) for s,p,n in a],[(s,p["id"],n) for s,p,n in b])
        self.assertEqual(len(a),9)
