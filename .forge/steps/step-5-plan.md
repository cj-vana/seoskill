# Step 5 Execution Plan: Perform actual local installation and final public-readiness review

## Goal
Run final validation, install the `seo-aeo` skill into the user-level Claude skills directory, verify the installed package matches source, and complete final Forge/public-readiness review without network-visible GitHub actions.

## Current Code Observations
- `scripts/install.sh` installs `.claude/skills/seo-aeo/` into `${CLAUDE_SKILLS_DIR:-$HOME/.claude/skills}/seo-aeo` and backs up only an existing exact `seo-aeo` target.
- `scripts/validate.sh` now checks required skill files, public docs/templates, safety text, Python tests, Node tests, and helper smoke commands.
- README documents validation, dry-run install, actual install, default target, backup behavior, and explicit separation from public GitHub creation/push actions.
- Safe inspection found no existing `$HOME/.claude/skills/seo-aeo` directory before install.
- Steps 1-4 are committed, with remaining active Forge planning/research artifacts still needing final bookkeeping.

## Files to Change
- `.forge/steps/step-5-plan.md` — record this execution plan.
- `.forge/reviews/claude-step-5.json` — save Step 5 review.
- `.forge/reviews/final-claude-review.json` — save final project review.
- Active `.forge/` project, plan, research, and obsolete prior-run step/review deletions may be included in final bookkeeping.

## Ordered Implementation Checklist
1. Run `scripts/validate.sh` locally.
2. Run `scripts/install.sh --dry-run` against the real default target and inspect planned actions.
3. Run `scripts/install.sh` against the real default target after dry-run succeeds.
4. Verify `$HOME/.claude/skills/seo-aeo/SKILL.md` exists.
5. Run `diff -qr .claude/skills/seo-aeo "$HOME/.claude/skills/seo-aeo"` to confirm the installed package matches the source package.
6. Run `scripts/validate.sh` again after installation.
7. Check `git status --short --ignored` to confirm generated caches and `.forge.bak.*` remain ignored and no private/generated artifacts are staged.
8. Stage Step 5 review files and final active Forge bookkeeping for review.
9. Request Step 5 Forge reviewer approval.
10. Commit the Step 5 checkpoint.
11. Request final Forge review on the whole project, save `.forge/reviews/final-claude-review.json`, and commit it if approved.
12. Stop before any GitHub repository creation, push, tag, or release action.

## Interfaces and Data Contracts
- Actual install target: `$HOME/.claude/skills/seo-aeo`.
- Source package: `.claude/skills/seo-aeo/`.
- No network-visible GitHub actions are part of this step.
- `/seo-aeo` should be discoverable from the user-level skill path after Claude Code reload/restart if needed.

## Verification Plan
- Canonical: `scripts/validate.sh` before install.
- Dry run: `scripts/install.sh --dry-run`.
- Actual install: `scripts/install.sh`.
- Install presence: `test -f "$HOME/.claude/skills/seo-aeo/SKILL.md"`.
- Package match: `diff -qr .claude/skills/seo-aeo "$HOME/.claude/skills/seo-aeo"`.
- Canonical: `scripts/validate.sh` after install.
- Public boundary: `git status --short --ignored`.

## Stop Conditions
- Stop if dry-run shows a target other than `$HOME/.claude/skills/seo-aeo`.
- Stop if an existing target is not a directory or backup creation would fail.
- Stop if installed files differ from the source package.
- Stop before creating, pushing, or configuring any public GitHub repository.
