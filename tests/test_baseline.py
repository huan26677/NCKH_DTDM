import contextlib
import io
import json
from pathlib import Path
import tempfile
import unittest

from ast_clone.baseline import select_function, compare_sources, MAX_SOURCE_BYTES
from examples.compare_baseline import A, B, main


class BaselineTests(unittest.TestCase):
    def test_identical_and_different_sources(self):
        self.assertEqual(compare_sources(A, A).match.distance, 0)
        self.assertGreater(compare_sources(A, B).match.distance, 0)

    def test_selection_and_ambiguity(self):
        source = "def a():\n    pass\ndef b():\n    return 2"
        self.assertEqual(select_function(source, "b").name, "b")
        with self.assertRaises(ValueError):
            select_function(source)
        with self.assertRaises(ValueError):
            select_function(source, "missing")
        with self.assertRaises(ValueError):
            select_function("def a():\n    pass\ndef a():\n    pass", "a")

    def test_reject_nonfunction_and_syntax(self):
        with self.assertRaises(ValueError):
            select_function("x = 1")
        with self.assertRaises(SyntaxError):
            select_function("def broken(:\n    pass")
        with self.assertRaises(SyntaxError):
            select_function("def broken():\n    break")

    def test_no_execution_even_module_level(self):
        source = "raise RuntimeError('must not run')\ndef f():\n    raise Exception('must not run')"
        self.assertEqual(compare_sources(source, source).match.distance, 0)

    def test_source_size_limit(self):
        with self.assertRaises(ValueError):
            select_function("#" * (MAX_SOURCE_BYTES + 1))

    def test_demo_json(self):
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            self.assertEqual(main(["--json"]), 0)
        data = json.loads(out.getvalue())
        self.assertEqual(data["metadata"]["normalization_rules"], [])
        self.assertEqual(len(data["results"]), 3)
        self.assertEqual(data["results"][0]["match"]["distance"], 0)
        self.assertGreater(data["results"][1]["match"]["distance"], 0)

    def test_file_input_encoding_and_selection(self):
        with tempfile.TemporaryDirectory() as folder:
            left = Path(folder) / "left.py"
            right = Path(folder) / "right.py"
            raw = "# coding: latin-1\ndef f():\n    return 'caf\xe9'\ndef unused():\n    pass\n"
            left.write_bytes(raw.encode("latin-1"))
            right.write_text("def f():\n    return 'caf\xe9'", encoding="utf-8")
            out = io.StringIO()
            with contextlib.redirect_stdout(out):
                self.assertEqual(main([str(left), str(right), "--left-function", "f", "--json"]), 0)
            self.assertEqual(json.loads(out.getvalue())["results"][0]["match"]["distance"], 0)

    def test_cli_error(self):
        with tempfile.TemporaryDirectory() as folder:
            broken = Path(folder) / "broken.py"
            broken.write_text("def broken(:", encoding="utf-8")
            err = io.StringIO()
            with contextlib.redirect_stderr(err), self.assertRaises(SystemExit) as e:
                main([str(broken), str(broken)])
            self.assertEqual(e.exception.code, 2)
            self.assertIn("Input error", err.getvalue())
