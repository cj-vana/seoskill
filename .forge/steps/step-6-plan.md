# Step 6 Execution Plan: Final integration, packaging checks, and skill validation

## Goal
Validate the completed `.claude/skills/seo-aeo/` package end to end, fix any cross-file drift, and prepare it for final Forge review.

## Current Code Observations
- The skill package now includes `SKILL.md`, six workflow files, nine templates, three helper scripts, nine reference files, and six examples/evals.
- `SKILL.md` is concise and lists modes, intake requirements, phase order, output contract, side-effect rules, workflows, and examples.
- The repository is currently clean after Step 5 commit.
- No `.seo-aeo/` generated run artifacts exist in the skill repo.

## Files to Change
- `.claude/skills/seo-aeo/**` — only if final consistency checks find drift.
- `tests/**` — only if helper contracts drifted.
- `.forge/steps/step-6-plan.md` — this execution plan.
- `.forge/reviews/claude-step-6.json` — saved reviewer result after review.

## Ordered Implementation Checklist
1. Run Python unit tests for CSV profiler and repo inventory.
2. Run Node built-in tests for external tool planner.
3. Run smoke tests for `profile_csv.py`, `repo_inventory.py`, and `external_tools.mjs list`.
4. List all skill package files and confirm expected workflows/templates/reference/examples/scripts exist.
5. Run consistency checks for workflow mode/file mapping, template references, helper command references, user-decision phrases, and absence of generated `.seo-aeo/` artifacts.
6. Read `SKILL.md` cold and inspect representative workflow/example references for clarity.
7. Fix any drift found and rerun impacted verification.
8. Stage final integration files, request Forge review, save review JSON, and commit if approved.

## Interfaces and Data Contracts
- Skill package path remains `.claude/skills/seo-aeo/`.
- Helper CLI contracts remain unchanged from Step 3.
- No generated `.seo-aeo/runs` artifacts should remain in this repository.
- No source edits beyond consistency fixes are expected.

## Verification Plan
- Automated:
  - `python3 -m unittest tests/test_profile_csv.py tests/test_repo_inventory.py`
  - `node --test tests/test_external_tools.mjs`
  - `python3 .claude/skills/seo-aeo/scripts/profile_csv.py tests/fixtures/gsc_queries.csv --json`
  - `python3 .claude/skills/seo-aeo/scripts/repo_inventory.py . --json`
  - `node .claude/skills/seo-aeo/scripts/external_tools.mjs list`
  - `find .claude/skills/seo-aeo -type f | sort`
  - Custom Python consistency check for referenced workflow/template/reference/example files and required user-decision phrases.
- Manual: read `SKILL.md` and confirm a future Claude session would know what to ask, when to run helpers, when to stop for approvals, and when not to edit.
- Regression: ensure validation leaves no `tests/__pycache__`, `.seo-aeo/`, tool output, or other generated artifacts.

## Stop Conditions
- Stop if final validation reveals a helper/docs contract mismatch that requires changing a public CLI interface.
- Stop if any example or workflow implies live tool execution, target repo editing, publishing, or external issue/PR creation without approval.
- Stop if final validation creates artifacts that need a `.gitignore`; inspect before adding ignore rules.
