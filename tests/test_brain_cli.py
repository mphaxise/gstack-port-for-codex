from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory
import unittest


SCRIPTS = Path(__file__).resolve().parents[1] / "scripts"


class BrainCLITests(unittest.TestCase):
    def test_explicit_corpus_checks_are_read_only(self):
        with TemporaryDirectory() as tmp:
            root = Path(tmp) / "custom"
            doctor = [sys.executable, SCRIPTS / "brain_doctor.py", "--check-only", "--brain-root", root]
            search = [sys.executable, SCRIPTS / "brain_search.py", "--brain-root", root, "copper"]
            self.assertEqual(subprocess.run(doctor, capture_output=True).returncode, 1)
            self.assertEqual(subprocess.run(search, capture_output=True).returncode, 2)
            self.assertFalse(root.exists())
            folder = root / "ideas"
            folder.mkdir(parents=True)
            (folder / "example.md").write_text("# Copper fixture\n")
            result = subprocess.run(search, check=True, text=True, capture_output=True)
            self.assertIn("Copper fixture", result.stdout)
            self.assertEqual(list(root.iterdir()), [folder])
