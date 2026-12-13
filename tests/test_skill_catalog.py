from pathlib import Path
import sys
from tempfile import TemporaryDirectory
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from check_skill_catalog import check_skills


class SkillCatalogTests(unittest.TestCase):
    def test_resolved_copies_can_drift_or_shadow_each_other(self):
        with TemporaryDirectory() as tmp:
            root = Path(tmp)
            source = root / "skills"
            target = root / "active"
            (source / "query").mkdir(parents=True)
            target.mkdir()
            for path in (source / "query", target):
                (path / "SKILL.md").write_text("lookup")
                (path / "reference.md").write_text("current")

            entry = {"name": "query", "path": str(target / "SKILL.md"), "enabled": True}
            self.assertEqual(check_skills([entry], ["query"], source), [])
            self.assertIn("found 2", check_skills([entry, entry], ["query"], source)[0])
            self.assertIn("found 0", check_skills([{**entry, "enabled": False}], ["query"], source)[0])
            (target / "reference.md").write_text("stale")
            self.assertIn("query/reference.md", check_skills([entry], ["query"], source)[0])
