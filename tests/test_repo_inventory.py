import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / ".claude/skills/seo-aeo/scripts/repo_inventory.py"


def run_json(path):
    result = subprocess.run([sys.executable, str(SCRIPT), str(path), "--json"], check=True, text=True, capture_output=True)
    return json.loads(result.stdout)


class RepoInventoryTests(unittest.TestCase):
    def test_detects_next_markers_and_seo_files(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "next.config.js").write_text("module.exports = {}\n")
            (root / "app").mkdir()
            (root / "app/page.tsx").write_text("export const metadata = { title: 'Home' }\n")
            (root / "robots.txt").write_text("User-agent: *\nAllow: /\n")
            (root / "llms.txt").write_text("# Example\n")
            inventory = run_json(root)
        self.assertIn("next", {item["name"] for item in inventory["frameworks"]})
        self.assertIn("robots.txt", inventory["seo_files"])
        self.assertIn("llms.txt", inventory["seo_files"])
        self.assertIn("app/page.tsx", inventory["route_candidates"])

    def test_detects_schema_candidates(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "src").mkdir()
            (root / "src/schema.ts").write_text("const data = { '@context': 'https://schema.org' }\n")
            inventory = run_json(root)
        self.assertIn("src/schema.ts", inventory["schema_candidates"])

    def test_missing_directory_exits_nonzero(self):
        result = subprocess.run([sys.executable, str(SCRIPT), "/definitely/missing/path", "--json"], text=True, capture_output=True)
        self.assertNotEqual(result.returncode, 0)


if __name__ == "__main__":
    unittest.main()
