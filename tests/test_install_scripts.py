import os
import subprocess
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
INSTALL = ROOT / "scripts/install.sh"
UNINSTALL = ROOT / "scripts/uninstall.sh"


def run_script(script, skills_dir, *args):
    env = {**os.environ, "CLAUDE_SKILLS_DIR": str(skills_dir)}
    return subprocess.run([str(script), *args], cwd=ROOT, env=env, text=True, capture_output=True, check=True)


class InstallScriptTests(unittest.TestCase):
    def test_install_dry_run_does_not_mutate_target(self):
        with tempfile.TemporaryDirectory() as tmp:
            skills_dir = Path(tmp) / "skills"
            result = run_script(INSTALL, skills_dir, "--dry-run")
            self.assertIn("Dry run complete: would install", result.stdout)
            self.assertFalse((skills_dir / "seo-aeo").exists())

    def test_install_copies_skill_to_temp_skills_dir(self):
        with tempfile.TemporaryDirectory() as tmp:
            skills_dir = Path(tmp) / "skills"
            run_script(INSTALL, skills_dir)
            self.assertTrue((skills_dir / "seo-aeo/SKILL.md").is_file())
            self.assertTrue((skills_dir / "seo-aeo/scripts/profile_csv.py").is_file())
            self.assertFalse((skills_dir / "seo-aeo/.forge").exists())

    def test_install_replaces_existing_target_with_backup(self):
        with tempfile.TemporaryDirectory() as tmp:
            skills_dir = Path(tmp) / "skills"
            existing = skills_dir / "seo-aeo"
            existing.mkdir(parents=True)
            (existing / "custom.txt").write_text("user change")
            run_script(INSTALL, skills_dir)
            backups = list(skills_dir.glob("seo-aeo.backup.*"))
            self.assertEqual(len(backups), 1)
            self.assertEqual((backups[0] / "custom.txt").read_text(), "user change")
            self.assertTrue((skills_dir / "seo-aeo/SKILL.md").is_file())

    def test_uninstall_removes_only_exact_target(self):
        with tempfile.TemporaryDirectory() as tmp:
            skills_dir = Path(tmp) / "skills"
            run_script(INSTALL, skills_dir)
            sibling = skills_dir / "other-skill"
            sibling.mkdir()
            run_script(UNINSTALL, skills_dir)
            self.assertFalse((skills_dir / "seo-aeo").exists())
            self.assertTrue(sibling.is_dir())

    def test_uninstall_dry_run_does_not_remove_target(self):
        with tempfile.TemporaryDirectory() as tmp:
            skills_dir = Path(tmp) / "skills"
            run_script(INSTALL, skills_dir)
            result = run_script(UNINSTALL, skills_dir, "--dry-run")
            self.assertIn("Dry run complete: would remove", result.stdout)
            self.assertTrue((skills_dir / "seo-aeo/SKILL.md").is_file())

    def test_install_handles_skills_dir_with_spaces(self):
        with tempfile.TemporaryDirectory(prefix="skills dir ") as tmp:
            skills_dir = Path(tmp) / "claude skills"
            run_script(INSTALL, skills_dir)
            self.assertTrue((skills_dir / "seo-aeo/SKILL.md").is_file())


if __name__ == "__main__":
    unittest.main()
