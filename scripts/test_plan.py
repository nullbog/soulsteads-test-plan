"""Regression checks for the Markdown and generated case contract."""
import shutil
import sys
import tempfile
import unittest
from pathlib import Path

sys.dont_write_bytecode = True
from plan import ROOT, cases, manifest, observations


class PlanTests(unittest.TestCase):
    def test_ordered_outcomes(self):
        self.assertEqual(observations("1. Reload\n   on tablet\n2. Sign out",
                                      "1. The same ID is visible\n2. Login returns")[0],
                         {"step": 1, "action": "Reload\n   on tablet", "expected": "The same ID is visible"})

    def test_reject_missing_extra_reordered_and_placeholders(self):
        for expected in ("", "1. Loaded", "2. Loaded\n1. Signed out", "1. Loaded\n1. Signed out",
                         "1. Loaded\n2. Signed out\n3. Overflow", "1. Loaded\n2. ", "1. TBD\n2. Signed out",
                         "1. Reload\n2. Signed out"):
            with self.subTest(expected=expected), self.assertRaises(ValueError):
                observations("1. Reload\n2. Sign out", expected)

    def test_source_metadata_and_text_must_match(self):
        with tempfile.TemporaryDirectory() as tmp:
            # A parent directory called tests must not hide the real plan.
            root = Path(tmp) / "tests" / "plan"
            for name in ("journeys", "tests", "reference"):
                (root / name).mkdir(parents=True)
            shutil.copy(ROOT / "reference/dispatch-prerequisites.json", root / "reference")
            source = next((ROOT / "journeys").glob("01-*.md"))
            shutil.copy(source, root / "journeys")
            entries = cases(root)
            for item, text in entries.values():
                (root / item["concept_file"]).write_text(text)
            self.assertEqual(len(entries), manifest(root)["count"])
            item, text = next(iter(entries.values()))
            path = root / item["concept_file"]
            for stale in (text.replace("### Expected results", "### Old results"),
                          text.replace("x-soulsteads-human-gate:", "stale-gate:")):
                path.write_text(stale)
                with self.assertRaisesRegex(ValueError, "stale concept"):
                    manifest(root)
            shutil.copy(source, root / "journeys/duplicate.md")
            with self.assertRaisesRegex(ValueError, "duplicate test ID"):
                cases(root)

    def test_personal_continuity_summary_accounts_for_each_backend_lane(self):
        from run_record import summary

        tid = "UI-ACCEPT-52"
        case = cases()[tid][0]
        report = summary({tid: case}, {}, [])
        self.assertEqual(report["missing"], [
            {"test_id": tid, "variant": "personal-sqlite"},
            {"test_id": tid, "variant": "team-postgresql"},
            {"test_id": tid, "variant": "team-sqlite"},
        ])
        self.assertFalse(report["complete_pass"])

    def test_legacy_gates_and_order(self):
        entries = cases()
        self.assertGreaterEqual(len(entries), 235)
        self.assertEqual(list(entries)[214:235], [f"UI-ACCEPT-{n:02}" for n in range(1, 22)])
        for tid in ("WEB-01", "PRODUCT-WEBSITE-WEB-01", "UI-ACCEPT-18", "CHATAPP-01"):
            self.assertTrue(entries[tid][0]["human_gate"], tid)
        self.assertEqual(entries["UI-ACCEPT-18"][0]["depends_on"], [])


if __name__ == "__main__":
    unittest.main()
