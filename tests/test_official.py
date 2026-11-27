import unittest
from experiments.run_official import validate_rows, summarize
from experiments.evaluation_data import pair_fields

class OfficialTests(unittest.TestCase):
    def setUp(self):
        self.p=dict(id="p",left_id="a",right_id="b",label=1,transformation="R1",split="test",hard_negative=False)
        self.r={**pair_fields(self.p),"method":"AST","score":1.0,"similarity":1.0,"distance":0,"left_size":3,"right_size":3,"status":"ok"}

    def test_validate(self):
        self.assertEqual(validate_rows([self.r],[self.p],("AST",)),{"AST":[self.r]})

    def test_label_mismatch(self):
        with self.assertRaises(ValueError):
            validate_rows([{**self.r,"label":0}],[self.p],("AST",))

    def test_missing_duplicate(self):
        with self.assertRaises(ValueError):
            validate_rows([self.r,self.r],[self.p],("AST",))

    def test_score_mismatch(self):
        with self.assertRaises(ValueError):
            validate_rows([{**self.r,"score":.1}],[self.p],("AST",))

    def test_frozen_prediction(self):
        fs={k:{"source_kind":"fixture"} for k in ("a","b")}
        results,common=summarize({"AST":[self.r]},{"AST":1.0},fs)
        self.assertEqual(common,{"p"})
        self.assertEqual(results["AST"]["eligible_cohort"]["tp"],1)
