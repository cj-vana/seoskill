# Step 4 Execution Plan: Add strict CI and repository readiness configuration

## Goal
Add GitHub Actions and repository configuration that validate the public package without running live SEO crawls or hidden external tool execution.

## Current Code Observations
- `scripts/validate.sh` is the canonical local validation command and currently runs shell syntax checks, Python unit tests, Node tests, and helper smoke commands.
- README documents `scripts/validate.sh`, `scripts/install.sh --dry-run`, and temp `CLAUDE_SKILLS_DIR` usage.
- `.github/` currently contains only PR and issue templates.
- There is no existing CI workflow, Dependabot config, or `.editorconfig`.
- The repo has no package manifest or Python dependency file, so CI should avoid assuming project dependencies beyond Python, Node, shell, and optional ShellCheck.

## Files to Change
- `.github/workflows/ci.yml` — least-privilege CI workflow for validation, installer smoke checks, public docs checks, ShellCheck, and no-live-crawl guardrails.
- `.github/dependabot.yml` — GitHub Actions update configuration.
- `.editorconfig` — basic cross-editor formatting defaults.
- `scripts/validate.sh` — extend canonical validation to include public docs/template checks now that Step 3 files exist.
- `.forge/steps/step-4-plan.md` — record this execution plan.

## Ordered Implementation Checklist
1. Add `.editorconfig` with UTF-8, LF, final newline, 2-space YAML/Markdown indentation, and 4-space Python indentation.
2. Extend `scripts/validate.sh` with required public docs/templates and a Python content check for install, validation, safety, and privacy guidance.
3. Add `.github/workflows/ci.yml` using `permissions: contents: read`, `pull_request`/`push`, `actions/checkout`, `actions/setup-python`, `actions/setup-node`, `scripts/validate.sh`, temp installer dry-run/install checks, ShellCheck installation, and a guard that CI does not contain `--execute` or live SEO tool execution.
4. Add `.github/dependabot.yml` for weekly GitHub Actions updates.
5. Run local validation, CI content assertions, and whitespace checks.
6. Stage only Step 4 config/script/plan files for review.
7. Request Forge reviewer approval for staged Step 4 changes.

## Interfaces and Data Contracts
- CI must run `scripts/validate.sh`.
- CI must validate installer dry-run and temp install with `CLAUDE_SKILLS_DIR`.
- CI must not include `pull_request_target`, secrets, external SEO crawls, paid tools, or `external_tools.mjs run --execute`.
- `scripts/validate.sh` remains runnable locally without network access.

## Verification Plan
- Automated: Python assertion that CI includes `permissions`, `contents: read`, `scripts/validate.sh`, temp `CLAUDE_SKILLS_DIR`, and excludes `pull_request_target` and `--execute`.
- Canonical: `scripts/validate.sh`
- Automated: `git diff --check`
- Automated: `bash -n scripts/install.sh scripts/uninstall.sh scripts/validate.sh`

## Stop Conditions
- Pause if CI would require repository secrets or third-party paid tools.
- Pause if validation would require network access locally.
- Pause if a lint tool would require broad source rewrites outside Step 4 scope.
