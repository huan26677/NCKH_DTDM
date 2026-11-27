import unittest
from experiments.select_thresholds import select
from experiments.metrics import evaluate


def r(i,y,s,split="validation"):
    return {"id":str(i),"label":y,"score":s,"split":split,"transformation":"R1" if y else "none","status":"ok"}


class ThresholdTests(unittest.TestCase):
    def test_optimum_and_tie(self):
        rows=[r(1,1,.8),r(2,1,.9),r(3,0,.2),r(4,0,.3)]
        self.assertEqual(select(rows),.8)
        self.assertEqual(evaluate(rows,select(rows))["f1"],1.)
        self.assertEqual(select(list(reversed(rows))),.8)

    def test_never_test_or_train(self):
        for split in ("test","train"):
            with self.assertRaises(ValueError):
                select([r(1,1,.9,split),r(2,0,.1)])

    def test_no_single_class_threshold(self):
        self.assertIsNone(select([r(1,1,.9)]))

    def test_equal_scores_inclusive(self):
        rows=[r(1,1,.5),r(2,0,.5)]
        self.assertEqual(select(rows),.5)
        self.assertEqual(evaluate(rows,.5)["tp"],1)
