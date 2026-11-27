"""UI smoke tests with trusted demo text only; no execution of entered source."""
import unittest
from pathlib import Path

from ast_clone.baseline import MAX_SOURCE_BYTES
from ast_clone.ui_inputs import decode_upload, function_names
from streamlit.testing.v1 import AppTest


class InputTests(unittest.TestCase):
    def test_decode_python_encoding(self):
        raw = "# coding: latin-1\ndef f():\n    return 'é'\n".encode("latin-1")
        self.assertIn("é", decode_upload("test.py", raw))

    def test_upload_limits_and_extension(self):
        with self.assertRaises(ValueError):
            decode_upload("test.txt", b"def f(): pass")
        with self.assertRaises(ValueError):
            decode_upload("test.py", b" " * (MAX_SOURCE_BYTES + 1))

    def test_names_and_no_execution(self):
        self.assertEqual(function_names("raise RuntimeError('must not execute')\ndef f(): pass\ndef g(): pass"), ("f", "g"))
        self.assertEqual(function_names("def f(): pass\ndef f(): pass\ndef g(): pass"), ("g",))
        with self.assertRaises(ValueError):
            function_names("class C:\n    def f(self): pass")
        with self.assertRaises(SyntaxError):
            function_names("def f(: pass")


class AppTests(unittest.TestCase):
    def fresh(self):
        app = AppTest.from_file(str(Path(__file__).resolve().parents[1] / "app.py"), default_timeout=15).run()
        self.assertEqual(len(app.exception), 0)
        return app

    def compare(self, app):
        app.button[0].click().run()
        self.assertEqual(len(app.exception), 0)
        self.assertEqual(len(app.error), 0)
        self.assertEqual(len(app.metric), 4)
        return [m.value for m in app.metric]

    def test_default_r3_demo(self):
        values = self.compare(self.fresh())
        self.assertGreater(int(values[0]), 0)
        self.assertEqual(values[2:], ["0", "1.0000"])

    def test_identical_without_rules(self):
        app = self.fresh()
        for check in app.checkbox:
            check.set_value(False)
        app.text_area[1].set_value(app.text_area[0].value)
        app.run()
        self.assertEqual(self.compare(app), ["0", "1.0000", "0", "1.0000"])

    def test_different_and_multiple_functions(self):
        app = self.fresh()
        app.text_area[0].set_value("def spare(): pass\ndef f(x): return x + 1")
        app.text_area[1].set_value("def f(x): return x * 5")
        app.run()
        app.selectbox[0].set_value("f").run()
        values = self.compare(app)
        self.assertGreater(int(values[0]), 0)

    def test_bad_syntax_is_error_not_crash(self):
        app = self.fresh()
        app.text_area[0].set_value("def f(: pass").run()
        self.assertEqual(len(app.exception), 0)
        self.assertGreater(len(app.error), 0)
        self.assertTrue(app.button[0].disabled)

    def test_opaque_scope_does_not_execute(self):
        app = self.fresh()
        source = "raise RuntimeError('must never execute')\nasync def f(x):\n    if x:\n        return 1\n    return 0"
        app.text_area[0].set_value(source)
        app.text_area[1].set_value(source)
        app.run()
        self.assertEqual(self.compare(app), ["0", "1.0000", "0", "1.0000"])
        self.assertTrue(len(app.dataframe) >= 2)

    def test_all_demo_rules(self):
        for rule in ("R1", "R2", "R3"):
            with self.subTest(rule=rule):
                app = self.fresh()
                app.selectbox(key="function_A")  # confirm function selector present
                next(s for s in app.selectbox if s.label == "Mẫu minh họa").set_value(rule).run()
                self.assertEqual(self.compare(app)[2:], ["0", "1.0000"])

    def test_too_large_tree_reports_error(self):
        app = self.fresh()
        app.text_area[0].set_value("def f():\n" + "    pass\n" * 1501).run()
        app.button[0].click().run()
        self.assertEqual(len(app.exception), 0)
        self.assertGreater(len(app.error), 0)

    def test_invalid_encoding(self):
        with self.assertRaises((SyntaxError, UnicodeError, LookupError)):
            decode_upload("bad.py", b"# coding: unknown-encoding\npass\n")
