import os
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from build import build


class BuildTest(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.dir = Path(folder.name)
        self.first, self.second = self.dir / "one", self.dir / "two"
        for copy in (self.first, self.second):
            shutil.copytree(ROOT / "app", copy, ignore=shutil.ignore_patterns("__pycache__"))

    def bytes(self, source):
        target = self.dir / "app.pyz"
        build(source, target)
        return target.read_bytes()

    def test_time_rights_and_junk_do_not_matter(self):
        for file in self.second.iterdir():
            os.utime(file, (1_000_000_000, 1_000_000_000))
            file.chmod(0o600)
        (self.second / "__pycache__").mkdir()
        (self.second / "__pycache__/report.cpython-313.pyc").write_bytes(b"junk")
        self.assertEqual(self.bytes(self.first), self.bytes(self.second))

    def test_code_matters(self):
        with (self.second / "report.py").open("a") as file:
            file.write("# правка\n")
        self.assertNotEqual(self.bytes(self.first), self.bytes(self.second))

    def test_program_works(self):
        self.bytes(self.first)
        out = subprocess.run([sys.executable, self.dir / "app.pyz"], check=True,
                             capture_output=True, text=True).stdout
        self.assertEqual(out, "api=up db=down\n")
