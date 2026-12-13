from copy import deepcopy
import json
from pathlib import Path
import sys
import unittest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from check_upstream_review import differences, packages, validate


class ReviewTests(unittest.TestCase):
    def test_companion_edits_and_new_or_retired_packages(self):
        tree = {"SKILL.md": "root", "qa": "new", "qa/SKILL.md": "unchanged",
                "qa/sections/check.md": "content", "port": "new", "port/SKILL.md": "entry",
                "test/fake/SKILL.md": "ignored"}
        rows = {"qa": {"tree": "old"}, "gstack": {"tree": "root"},
                "old": {"tree": "retired"}, "alias": {"decision": "alias"}}
        self.assertEqual(differences(rows, packages("gstack", tree)),
                         {"changed": ["qa"], "removed": ["old"], "added": ["port"]})

    def test_missing_mapping_reason_or_pinned_tree_fails(self):
        review = json.loads((ROOT / "data/upstream-review.json").read_text())["gbrain"]
        mapping = json.loads((ROOT / "data/gbrain-skill-map.json").read_text())
        for field in ("reason", "decision", "tree"):
            with self.subTest(field=field), self.assertRaises(ValueError):
                broken = deepcopy(review)
                del broken["workflows"]["query"][field]
                validate("gbrain", broken, mapping)

    def test_coverage_of_previous_deferrals(self):
        records = json.loads((ROOT / "data/reconciliation-complete.json").read_text())
        deferred = [r for r in records["records"] + records["alternate_source_records"]
                    if r["decision"] == "reviewed-deferred"]
        self.assertEqual(len(deferred), 41)
        self.assertEqual(len({row["decision_reason"] for row in deferred}), 41)
