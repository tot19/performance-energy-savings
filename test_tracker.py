import json
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest
import xml.etree.ElementTree as ET

import tracker


class TrackerTests(unittest.TestCase):
    def setUp(self):
        tmp = TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name) / "copy"
        tracker.init_fork(self.root)
        self.source = self.root / "contributions.json"
        self.record = {
            "title": "Skip duplicate work",
            "pull_request": "https://github.com/example/tools/pull/42",
            "head_commit": "a" * 40,
            "status": "open",
            "merge_commit": None,
            "release": None,
            "deployment": "unverified",
        }
        self.data = {"example/tools#42": self.record}

    def test_current_pages(self):
        tracker.update(tracker.ROOT, check=True)

    def test_init_is_empty_and_standalone(self):
        self.assertEqual(json.loads(self.source.read_text()), {})
        self.assertFalse((self.root / "PACKAGES.md").exists())
        self.assertNotIn("PACKAGES.md", (self.root / "RELEASES.md").read_text())
        self.assertIn("0 contributions", (self.root / "README.md").read_text())
        ET.parse(self.root / "impact.svg")
        for name in tracker.TEMPLATE:
            self.assertTrue((self.root / name).is_file())

    def test_reports_are_optional_and_separate_from_pr_counts(self):
        reports = self.root / "REPORTS.md"
        register = self.root / "CONTRIBUTIONS.md"
        self.assertFalse(reports.exists())
        self.assertNotIn("REPORTS.md", register.read_text())
        reports.write_text("[Contributions](CONTRIBUTIONS.md)")
        tracker.update(self.root, check=False)
        self.assertIn("[Issue reports](REPORTS.md)", register.read_text())
        self.assertIn("0 contributions", register.read_text())
        self.assertEqual(reports.read_text(), "[Contributions](CONTRIBUTIONS.md)")
        reports.write_text("[Broken](missing.md)")
        with self.assertRaisesRegex(ValueError, "Broken link"):
            tracker.update(self.root, check=True)

    def test_init_never_resets_existing_directory(self):
        self.source.write_text(json.dumps(self.data))
        with self.assertRaises(FileExistsError):
            tracker.init_fork(self.root)
        self.assertEqual(json.loads(self.source.read_text()), self.data)

    def test_duplicate_key(self):
        self.source.write_text('{"x": {}, "x": {}}')
        with self.assertRaisesRegex(ValueError, "Duplicate"):
            tracker.update(self.root, check=False)

    def test_register_update_and_stale_pages(self):
        self.source.write_text(json.dumps(self.data))
        with self.assertRaisesRegex(ValueError, "Out of date"):
            tracker.update(self.root, check=True)
        tracker.update(self.root, check=False)
        tracker.update(self.root, check=True)
        self.assertIn(self.record["title"], (self.root / "CONTRIBUTIONS.md").read_text())
        self.assertNotIn(self.record["title"], (self.root / "README.md").read_text())

    def test_bad_register_fields(self):
        for field, value in [("head_commit", "abc"), ("status", "approved"),
                             ("title", "two\nlines"), ("title", "bad|cell"),
                             ("pull_request", "https://github.com/example/tools/pull/9"),
                             ("merge_commit", "b" * 40), ("deployment", "verified")]:
            with self.subTest(field=field), self.assertRaises(ValueError):
                tracker.render({"example/tools#42": {**self.record, field: value}})

    def test_unknown_fields_are_rejected(self):
        self.record["notes"] = "Exclude unreviewed material"
        with self.assertRaisesRegex(ValueError, "fields"):
            tracker.render(self.data)

    def test_missing_generated_page(self):
        (self.root / "RELEASES.md").unlink()
        with self.assertRaises(FileNotFoundError):
            tracker.update(self.root, check=True)
        tracker.update(self.root, check=False)
        tracker.update(self.root, check=True)

    def test_broken_link(self):
        (self.root / "START.md").write_text("[Missing](missing.md)")
        with self.assertRaisesRegex(ValueError, "Broken link"):
            tracker.update(self.root, check=True)

    def test_preserve_energy_evidence(self):
        summary = self.root / "impact.json"
        data = json.loads(summary.read_text())
        data["realized_electricity_savings_mwh"] = 0
        summary.write_text(json.dumps(data))
        with self.assertRaisesRegex(ValueError, "energy evidence"):
            tracker.update(self.root, check=False)
        self.assertEqual(json.loads(summary.read_text()), data)

    def test_release_requires_matching_comparison(self):
        merge, tag = "b" * 40, "c" * 40
        repo = "https://github.com/example/tools"
        release = {
            "tag": "v1", "url": f"{repo}/releases/tag/v1", "tag_commit": tag,
            "comparison": f"{repo}/compare/{merge}...{tag}", "included": False,
        }
        self.record.update(status="merged", merge_commit=merge, release=release)
        for included in (True, False):
            release["included"] = included
            impact = json.loads(tracker.render(self.data)["impact.json"])
            self.assertEqual(impact["changes_in_verified_releases"], int(included))
            self.assertIsNone(impact["realized_electricity_savings_mwh"])
            self.assertEqual(impact[tracker.CREDIT], 0)
        release["comparison"] = f"{repo}/compare/{tag}...{merge}"
        with self.assertRaisesRegex(ValueError, "release links"):
            tracker.render(self.data)

    def test_bounded_landing_and_complete_evidence(self):
        cpu = {"unit": "ms", "before": 100, "after": 80, "reduction_percent": 20}
        sample = {"workload": "Build", "measured_pairs": 8,
                  "median_cpu_time": cpu, "limitations": "One machine."}
        self.record.update(status="merged", merge_commit="b" * 40, measurements=[sample])
        data = {
            f"example/p{i}#42": {**self.record, "pull_request": f"https://github.com/example/p{i}/pull/42"}
            for i in range(20)
        }
        pages = tracker.render(data)
        landing = pages["README.md"]
        self.assertLessEqual(len(landing.split()), 350)
        self.assertLessEqual(landing.count("\n## "), 2)
        self.assertLess(landing.index("(START.md)"), landing.index("/pull/"))
        self.assertIn("0 MWh credited · Actual savings unknown", landing)
        self.assertEqual(landing.count("/pull/"), 3)
        for name in ("EVIDENCE.md", "CONTRIBUTIONS.md"):
            self.assertEqual(pages[name].count("/pull/"), 20)
        cpu["reduction_percent"] = 30
        with self.assertRaisesRegex(ValueError, "arithmetic"):
            tracker.render(data)
