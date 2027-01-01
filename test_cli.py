import tempfile, unittest
from pathlib import Path
from cli import scan, compare

class Tests(unittest.TestCase):
    def test_duplicate_and_edit(self):
        with tempfile.TemporaryDirectory() as d:
            p = Path(d)
            a = p / "V1__init.sql"; a.write_text("SELECT 1")
            old, errors = scan(p); self.assertEqual(errors, [])
            a.write_text("SELECT 2")
            (p / "V1_0__duplicate.sql").write_text("SELECT 3")
            new, errors = scan(p)
            self.assertTrue(errors)
            self.assertEqual(compare(old,new), ["changed: V1__init.sql"])
    def test_bad_filename(self):
        with tempfile.TemporaryDirectory() as d:
            (Path(d)/"Vfoo.sql").touch()
            self.assertTrue(scan(d)[1])
