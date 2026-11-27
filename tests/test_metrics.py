import unittest
from experiments.metrics import evaluate, common_ids


def row(i,label,score,rule="none",status="ok"):
    return dict(id=str(i),label=label,score=score,transformation=rule,status=status)


class MetricsTests(unittest.TestCase):
    def test_confusion_matrix(self):
        rows=[row(i,y,s) for i,(y,s) in enumerate([(1,.9)]*8+[(0,.9)]*2+[(1,.1)]*2+[(0,.1)]*8)]
        m=evaluate(rows,.5)
        self.assertEqual([m[k] for k in ("tp","fp","fn","tn")],[8,2,2,8])
        self.assertEqual([m[k] for k in ("precision","recall","f1","fpr")],[.8,.8,.8,.2])

    def test_all_negative_prediction(self):
        m=evaluate([row(1,1,.1),row(2,0,.1)],.5)
        self.assertIsNone(m["precision"])
        self.assertEqual(m["f1"],0)
        self.assertEqual(m["recall"],0)

    def test_all_positive_prediction(self):
        m=evaluate([row(1,1,.9),row(2,0,.9)],.5)
        self.assertEqual(m["fpr"],1)
        self.assertEqual(m["recall"],1)

    def test_empty_and_single_class(self):
        m=evaluate([],0)
        self.assertIsNone(m["f1"])
        self.assertIsNone(m["coverage"])
        self.assertIsNone(evaluate([row(1,1,1)],.5)["fpr"])

    def test_rule_groups_and_missing(self):
        m=evaluate([row(1,1,1,"R1+R2"),row(2,1,.1,"R2"),
                    row(3,1,None,"R3","missing"),row(4,0,0)],.5)
        self.assertEqual(m["recall_by_rule"]["R1"]["recall"],1)
        self.assertEqual(m["recall_by_rule"]["R2"]["recall"],.5)
        self.assertIsNone(m["recall_by_rule"]["R3"]["recall"])
        self.assertEqual(m["missing_positive"],1)
        self.assertEqual(m["eligible"],3)

    def test_invalid_rows(self):
        for r in (row(1,True,.5),row(1,2,.5),row(1,1,float("nan")),row(1,1,1.1),row(1,1,0,"R1","missing")):
            with self.assertRaises(ValueError):
                evaluate([r],.5)
        with self.assertRaises(ValueError):
            evaluate([row(1,1,1),row(1,0,0)],.5)

    def test_common_subset(self):
        a=[row(1,1,1),row(2,0,0)]
        b=[row(1,1,1),row(2,0,None,status="missing")]
        self.assertEqual(common_ids({"a":a,"b":b}),{"1"})
        self.assertEqual(evaluate(a,.5,{"1"})["eligible"],1)

    def test_inclusive_threshold(self):
        self.assertEqual(evaluate([row(1,1,.5)],.5)["tp"],1)
