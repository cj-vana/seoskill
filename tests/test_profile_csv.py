import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / ".claude/skills/seo-aeo/scripts/profile_csv.py"
FIXTURES = ROOT / "tests/fixtures"


def run_json(path):
    result = subprocess.run([sys.executable, str(SCRIPT), str(path), "--json"], check=True, text=True, capture_output=True)
    return json.loads(result.stdout)


class ProfileCsvTests(unittest.TestCase):
    def test_classifies_common_exports(self):
        expected = {
            "gsc_queries.csv": "gsc_csv",
            "ga4_pages.csv": "ga4_csv",
            "screaming_frog_internal.csv": "crawler_csv",
            "ahrefs_keywords.csv": "ahrefs_csv",
            "semrush_positions.csv": "semrush_csv",
        }
        for filename, source_type in expected.items():
            with self.subTest(filename=filename):
                profile = run_json(FIXTURES / filename)
                self.assertEqual(profile["likely_source"]["source_type"], source_type)
                self.assertGreater(profile["row_count"], 0)
                self.assertTrue(profile["headers"])

    def test_duplicate_headers_are_normalized(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "dup.csv"
            path.write_text("Query,Query,Clicks\na,b,1\n")
            profile = run_json(path)
        self.assertEqual(profile["headers"], ["query", "query_2", "clicks"])
        self.assertIn("query", profile["duplicate_headers"])
        self.assertIn("duplicate headers normalized", profile["warnings"])

    def test_known_export_reports_unknown_columns(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "gsc-extra.csv"
            path.write_text("Query,Clicks,Impressions,CTR,Position,Internal Notes\nwidgets,10,100,10%,3,keep\n")
            profile = run_json(path)
        self.assertEqual(profile["likely_source"]["source_type"], "gsc_csv")
        self.assertEqual(profile["unknown_columns"], ["internal notes"])
        self.assertEqual(profile["missing_expected_columns"], [])
        self.assertIn("unknown columns present for likely source", profile["warnings"])

    def test_known_export_reports_missing_expected_columns(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "gsc-missing.csv"
            path.write_text("Query,Clicks,Impressions\nwidgets,10,100\n")
            profile = run_json(path)
        self.assertEqual(profile["likely_source"]["source_type"], "gsc_csv")
        self.assertEqual(profile["missing_expected_columns"], ["ctr", "position"])
        self.assertEqual(profile["missing_required_columns"], [])
        self.assertIn("expected columns missing for likely source", profile["warnings"])

    def test_gsc_dimension_export_does_not_require_query_or_page(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "gsc-device.csv"
            path.write_text("Device,Clicks,Impressions,CTR,Position\nmobile,10,100,10%,3\n")
            profile = run_json(path)
        self.assertEqual(profile["likely_source"]["source_type"], "gsc_csv")
        self.assertEqual(profile["missing_required_columns"], [])

    def test_ga4_total_revenue_is_known_metric(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "ga4-revenue.csv"
            path.write_text("Landing page + query string,Sessions,Total revenue\n/,10,99\n")
            profile = run_json(path)
        self.assertEqual(profile["likely_source"]["source_type"], "ga4_csv")
        self.assertIn("total revenue", profile["detected_metrics"])
        self.assertNotIn("total revenue", profile["unknown_columns"])

    def test_ga4_acquisition_export_does_not_require_landing_page(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "ga4-acquisition.csv"
            path.write_text("Session source / medium,Sessions,Key events,Total revenue\ngoogle / organic,10,2,99\n")
            profile = run_json(path)
        self.assertEqual(profile["likely_source"]["source_type"], "ga4_csv")
        self.assertEqual(profile["missing_required_columns"], [])
        self.assertIn("key events", profile["detected_metrics"])
        self.assertIn("total revenue", profile["detected_metrics"])

    def test_unknown_schema_warns(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "custom.csv"
            path.write_text("foo,bar\n1,2\n")
            profile = run_json(path)
        self.assertEqual(profile["likely_source"]["source_type"], "generic_csv")
        self.assertIn("unknown source schema; confirm column meanings before analysis", profile["warnings"])

    def test_missing_file_exits_nonzero(self):
        result = subprocess.run([sys.executable, str(SCRIPT), str(FIXTURES / "missing.csv"), "--json"], text=True, capture_output=True)
        self.assertNotEqual(result.returncode, 0)


if __name__ == "__main__":
    unittest.main()
