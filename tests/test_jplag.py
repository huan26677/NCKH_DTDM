import json
from pathlib import Path
import tempfile
import unittest
import zipfile

from experiments.run_jplag import read_report

class JPlagReportTests(unittest.TestCase):
    def test_zero_is_real_and_missing_is_null(self):
        pairs=[dict(id="p",left_id="a",right_id="b",label=0,transformation="none",split="validation",hard_negative=False),
               dict(id="q",left_id="a",right_id="c",label=1,transformation="R1",split="validation",hard_negative=False)]
        with tempfile.TemporaryDirectory() as tmp:
            path=Path(tmp)/"r.zip"
            overview={"jplag_version":{"major":4,"minor":3,"patch":0},"match_sensitivity":3,
                      "language":"Python3 Parser","failed_submission_names":["s3"],
                      "submission_ids_to_comparison_file_name":{"s1":{"s2":"pair.json"}},
                      "metrics":[{"name":"AVG","topComparisons":[{"first_submission":"s1","second_submission":"s2","similarity":0.0}]}],
                      "total_comparisons":1,"execution_time":3}
            with zipfile.ZipFile(path,"w") as z:
                z.writestr("overview.json",json.dumps(overview))
                z.writestr("pair.json",json.dumps({"id1":"s1","id2":"s2","similarity":0.0}))
            rows,_=read_report(path,pairs,{"a":"s1","b":"s2","c":"s3"})
            self.assertEqual(rows[0]["score"],0.0)
            self.assertEqual(rows[0]["status"],"ok")
            self.assertIsNone(rows[1]["score"])
            self.assertEqual(rows[1]["reason"],"failed_submission")
