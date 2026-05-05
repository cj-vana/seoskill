# Step 2 Execution Plan: Add install, uninstall, and validation automation

## Goal
Add safe local automation for validating the skill package and installing or uninstalling it from the user-level Claude skills directory.

## Current Code Observations
- The canonical skill source is `.claude/skills/seo-aeo/`, and `SKILL.md` is present.
- Skill helper scripts live in `.claude/skills/seo-aeo/scripts/` and are currently runnable directly with Python or Node.
- There was no top-level `scripts/` directory before this step, so install automation can be added without merging existing scripts.
- Tests currently cover the CSV profiler, repo inventory, and external tool planner but not installer behavior.
- Step 1 added ignore rules for generated caches and archived Forge backups.

## Files to Change
- `scripts/install.sh` — install the source skill into `${CLAUDE_SKILLS_DIR:-$HOME/.claude/skills}/seo-aeo` with dry-run and backup-replace behavior.
- `scripts/uninstall.sh` — uninstall only the exact `seo-aeo` target with dry-run support.
- `scripts/validate.sh` — canonical local/CI validation script.
- `tests/test_install_scripts.py` — Python tests for dry-run, temp install, replacement backup, uninstall, and path-with-spaces behavior.
- `.forge/steps/step-2-plan.md` — record this execution plan.

## Ordered Implementation Checklist
1. Write `scripts/install.sh` with strict shell settings, repo-root detection, `--dry-run`, `CLAUDE_SKILLS_DIR` override, exact target checks, parent creation, backup-and-replace for existing target, and copy of `.claude/skills/seo-aeo/` only.
2. Write `scripts/uninstall.sh` with strict shell settings, `--dry-run`, exact target safety checks, and removal only of `${CLAUDE_SKILLS_DIR:-$HOME/.claude/skills}/seo-aeo`.
3. Write `scripts/validate.sh` to check required source files, run Python tests, run Node tests, run helper smoke commands, and verify safety phrases in `SKILL.md`.
4. Mark the shell scripts executable.
5. Add `tests/test_install_scripts.py` using temporary directories for install targets, including dry-run no-mutation, actual install, replacement backup, uninstall, and spaces in `CLAUDE_SKILLS_DIR`.
6. Run shell syntax checks, Python tests, Node tests, installer dry-run, temp install verification, and `scripts/validate.sh`.
7. Stage only Step 2 scripts/tests/plan for review.
8. Request Forge reviewer approval for staged Step 2 changes.

## Interfaces and Data Contracts
- `scripts/install.sh [--dry-run]` installs `.claude/skills/seo-aeo/` to `${CLAUDE_SKILLS_DIR:-$HOME/.claude/skills}/seo-aeo`.
- Existing target behavior: move the existing exact target to a timestamped sibling backup before copying the source.
- `scripts/uninstall.sh [--dry-run]` removes only the exact installed `seo-aeo` directory.
- `scripts/validate.sh` is the canonical validation command used locally and later by CI.

## Verification Plan
- Automated: `bash -n scripts/install.sh scripts/uninstall.sh scripts/validate.sh`
- Automated: `python3 -m unittest tests/test_profile_csv.py tests/test_repo_inventory.py tests/test_install_scripts.py`
- Automated: `node --test tests/test_external_tools.mjs`
- Smoke: `CLAUDE_SKILLS_DIR="$(mktemp -d)" scripts/install.sh --dry-run`
- Smoke: `tmp="$(mktemp -d)"; CLAUDE_SKILLS_DIR="$tmp" scripts/install.sh; test -f "$tmp/seo-aeo/SKILL.md"`
- Canonical: `scripts/validate.sh`

## Stop Conditions
- Pause before touching the real `$HOME/.claude/skills` directory; Step 2 tests and smoke checks must use temp targets or dry-run only.
- Pause if installer behavior could remove or move anything outside the exact `seo-aeo` target.
- Pause if validation requires a dependency or network access not already part of the repo/toolchain.
