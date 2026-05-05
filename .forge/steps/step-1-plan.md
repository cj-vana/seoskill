# Step 1 Execution Plan: Preserve profiler hardening and add repository hygiene boundaries

## Goal
Lock in the CSV profiler hardening already present in the working tree and add public repository hygiene rules so generated/private artifacts are not staged.

## Current Code Observations
- `.claude/skills/seo-aeo/scripts/profile_csv.py` already contains the intended GSC dimension-export and GA4 acquisition/revenue hardening.
- `tests/test_profile_csv.py` already contains regression tests for GSC device exports, GA4 total revenue, and GA4 acquisition source/medium exports.
- No `.gitignore` exists in the repository.
- Generated/local-only artifacts are currently present: `.pytest_cache/` and `.forge.bak.1778009124/`.
- The fresh Forge run intentionally replaced older tracked `.forge` step/review artifacts, so this step should keep current Forge files but prevent archived backups from being included.

## Files to Change
- `.gitignore` — add public-boundary ignore rules for generated/private artifacts.
- `.claude/skills/seo-aeo/scripts/profile_csv.py` — preserve existing hardening changes.
- `tests/test_profile_csv.py` — preserve existing regression tests.
- `.forge/steps/step-1-plan.md` — record this execution plan.

## Ordered Implementation Checklist
1. Add `.gitignore` entries for `.seo-aeo/`, Python caches, test caches, build/dist outputs, local logs, virtual environments, Node dependencies, and `.forge.bak.*/`.
2. Confirm ignore rules do not hide `.claude/skills/seo-aeo/`, `tests/`, `.github/`, public docs, or active `.forge/` files.
3. Run Python profiler and repo-inventory unit tests.
4. Run Node external tool tests and helper smoke commands.
5. Inspect git status to confirm generated/private artifacts remain untracked or ignored and only intended Step 1 files are candidates for staging.
6. Stage only Step 1 source/test/hygiene files plus this execution plan for review.
7. Request Forge reviewer approval for the staged Step 1 changes.

## Interfaces and Data Contracts
- `profile_csv.py INPUT [--json] [--markdown] [--max-sample-rows N] [--output PATH]` remains unchanged.
- `.gitignore` must exclude generated/private artifacts without excluding source files, tests, docs, or GitHub configuration.

## Verification Plan
- Automated: `python3 -m unittest tests/test_profile_csv.py tests/test_repo_inventory.py`
- Automated: `node --test tests/test_external_tools.mjs`
- Smoke: `python3 .claude/skills/seo-aeo/scripts/profile_csv.py tests/fixtures/gsc_queries.csv --json >/dev/null`
- Smoke: `python3 .claude/skills/seo-aeo/scripts/repo_inventory.py . --json >/dev/null`
- Smoke: `node .claude/skills/seo-aeo/scripts/external_tools.mjs list >/dev/null`
- Regression: `git status --short` should not show generated caches or archived Forge backups as public package candidates.

## Stop Conditions
- Pause if any test fails for reasons outside the profiler hardening or ignore rules.
- Pause if ignore rules would hide skill source, tests, docs, active Forge files, or GitHub configuration.
- Pause before deleting archived Forge backups or generated artifacts; this step only ignores them.
