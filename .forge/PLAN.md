# Forge Implementation Plan

## Overview
Prepare the existing `seo-aeo` Claude Code skill repository for local user-level installation and public GitHub release readiness. The work packages the already-built skill without changing its safety model, includes the current CSV-profiler hardening fixes, adds safe install/validate automation, installs the skill on this machine after dry-run validation, and adds public repository assets such as README, MIT license, contributing/security/support docs, issue/PR templates, CI, and repository hygiene files.

## Technical Decisions
- **Canonical skill source:** Keep `.claude/skills/seo-aeo/` as the source of truth. Installer scripts copy that directory into the user-level skills directory. Research refs: ITEM-stack-1, ITEM-architecture-1, ITEM-prior-art-1.
- **Install target:** Default to `~/.claude/skills/seo-aeo`; support an override environment variable for dry-run/tests and advanced use. Research refs: ITEM-stack-7, ITEM-architecture-2.
- **Overwrite behavior:** Backup-and-replace by default when an existing target exists, scoped only to the exact `seo-aeo` target directory. User decision; risk refs: ITEM-pitfalls-1, ITEM-pitfalls-9.
- **Distribution path:** Defer plugin/marketplace metadata. Public docs focus on direct clone/install and Claude Code user-level skill installation. Research refs: ITEM-stack-2, ITEM-architecture-3.
- **CI posture:** Use strict practical CI: Python tests, Node tests, helper smoke tests, install dry-run, validation script, lint checks where available, markdown/public-file checks, and no live SEO/network crawls. Research refs: ITEM-stack-4, ITEM-stack-5, ITEM-pitfalls-7, ITEM-pitfalls-8.
- **Docs and community health:** Add MIT license, README, CONTRIBUTING, SECURITY, SUPPORT, CODE_OF_CONDUCT, PR template, issue templates, and public usage/security warnings. Research refs: ITEM-stack-10, ITEM-architecture-8, ITEM-pitfalls-10.
- **Public data policy:** Ship minimal examples and synthetic fixtures only. Warn about sensitive analytics/search exports in README and issue templates, while preserving current profiler sample-row behavior. Research refs: ITEM-pitfalls-4, ITEM-pitfalls-11.
- **No release artifact:** Do not create a zip/tar release artifact for v1. User decision.
- **Network-visible actions:** Prepare for `cj-vana/seoskill`, but stop before creating/pushing a public GitHub repo unless separately approved. Project constraint.

## Implementation Steps

### Step 1: Preserve profiler hardening and add repository hygiene boundaries
**Goal:** Lock in the existing CSV-profiler fixes, add repository hygiene rules, and separate public source from generated/private artifacts.
**Why now:** The working tree already contains intentional profiler fixes, and public-readiness work needs `.gitignore`/boundary rules before CI/docs scripts are added.
**Dependencies:** Fresh Forge project brief and prior skill implementation.
**Files:**
- Modify `.claude/skills/seo-aeo/scripts/profile_csv.py`
- Modify `tests/test_profile_csv.py`
- Create or update `.gitignore`
- Potentially add `tests/test_public_package.py` or similar public-boundary tests if needed
**Existing code to inspect first:**
- `.claude/skills/seo-aeo/scripts/profile_csv.py`
- `tests/test_profile_csv.py`
- Existing top-level file tree and `git status`
- `.forge.bak.*` and generated cache directories
**Implementation plan:**
1. Review the current uncommitted profiler diff and ensure it matches the fictional-project test findings: GSC dimension exports, GA4 acquisition exports, GA4 revenue/key-event metrics.
2. Add or preserve regression tests for those cases in `tests/test_profile_csv.py`.
3. Add `.gitignore` entries for generated/private artifacts: `.seo-aeo/`, `__pycache__/`, `.pytest_cache/`, build/dist outputs, tool logs, and archived `.forge.bak.*` directories.
4. Decide whether archived previous Forge artifacts should remain untracked only or be excluded from public package boundaries; do not delete user history unless explicitly needed.
5. Run Python and Node tests plus helper smoke checks.
6. Stage only the profiler/test/hygiene files for Step 1 review.
**Contracts and interfaces:**
- `profile_csv.py INPUT [--json] [--markdown] [--max-sample-rows N] [--output PATH]` remains unchanged.
- `.gitignore` must not hide source files under `.claude/skills/seo-aeo/`, tests, docs, or GitHub config.
**State/data changes:**
- Keeps current uncommitted profiler hardening as source changes.
- Adds ignore rules for generated/local-only files.
**Edge cases:**
- GSC exports with `device`, `country`, `date`, or `search appearance` but no `query`/`page` should not warn about missing required dimensions.
- GA4 acquisition/source-medium exports should not require landing-page columns.
- GA4 `total revenue`, `key events`, and engagement metrics should be known metrics.
- `.forge.bak.*` should not accidentally be included in public repo scope.
**Acceptance criteria:**
- Python tests include regression coverage for the profiler hardening.
- No generated cache or archived Forge backup is staged accidentally.
- Current helper tests and smoke checks pass.
**Verification commands:**
- `python3 -m unittest tests/test_profile_csv.py tests/test_repo_inventory.py`
- `node --test tests/test_external_tools.mjs`
- `python3 .claude/skills/seo-aeo/scripts/profile_csv.py tests/fixtures/gsc_queries.csv --json >/dev/null`
- `python3 .claude/skills/seo-aeo/scripts/repo_inventory.py . --json >/dev/null`
- `node .claude/skills/seo-aeo/scripts/external_tools.mjs list >/dev/null`
- `git status --short`
**Manual validation:**
- Inspect `.gitignore` to confirm it protects generated/private files without hiding repo source.
**Risks:**
- Over-broad ignore rules could hide public docs or skill source. Mitigate with explicit patterns and `git status --short`. Research refs: ITEM-pitfalls-4, ITEM-pitfalls-11.
**Out of scope for this step:**
- Installer scripts, public docs, CI, and actual local installation.

### Step 2: Add install, uninstall, and validation automation
**Goal:** Provide safe local automation for installing the skill into the user-level Claude skills directory and validating source/installed package integrity.
**Why now:** README and CI should call real scripts rather than documenting untested manual commands.
**Dependencies:** Step 1 hygiene and stable source tree.
**Files:**
- Create `scripts/install.sh`
- Create `scripts/uninstall.sh`
- Create `scripts/validate.sh`
- Create tests for installer behavior if feasible, e.g. `tests/test_install_scripts.py`
- Update `.gitignore` only if script tests create temporary output patterns that need ignoring
**Existing code to inspect first:**
- `.claude/skills/seo-aeo/SKILL.md`
- `.claude/skills/seo-aeo/scripts/*`
- `tests/*`
- Current shell availability and platform assumptions
**Implementation plan:**
1. Implement `scripts/validate.sh` to check required skill files, run Python tests, run Node tests, run helper smoke commands, and confirm safety phrases/key docs exist.
2. Implement `scripts/install.sh` with `--dry-run`, `--yes` if needed, `CLAUDE_SKILLS_DIR` override, default target `~/.claude/skills`, and backup-and-replace behavior for only `seo-aeo`.
3. Implement `scripts/uninstall.sh` with dry-run support and exact-target safeguards; avoid deleting broader Claude config.
4. Ensure scripts use safe shell settings, quote paths, and work when paths contain spaces.
5. Add Python tests that exercise install dry-run and real copy into a temporary `CLAUDE_SKILLS_DIR`, including replacement/backup behavior.
6. Run ShellCheck if available; if not available, run bash syntax checks and document CI installation.
**Contracts and interfaces:**
- `scripts/install.sh [--dry-run]` installs `.claude/skills/seo-aeo/` to `${CLAUDE_SKILLS_DIR:-$HOME/.claude/skills}/seo-aeo`.
- Existing target behavior: move existing `seo-aeo` to a timestamped backup sibling, then copy source.
- `scripts/uninstall.sh [--dry-run]` removes only the exact installed `seo-aeo` directory.
- `scripts/validate.sh` is the canonical local and CI validation command.
**State/data changes:**
- Scripts are added.
- Tests may create temporary install targets under temp directories only.
**Edge cases:**
- Existing install with user customizations is backed up, not deleted.
- Installer path contains spaces.
- Source skill directory missing or `SKILL.md` absent should fail.
- `CLAUDE_SKILLS_DIR` points to a temporary test directory.
**Acceptance criteria:**
- Installer dry-run reports planned actions without mutating target.
- Installer can install into a temp skills dir and produce a valid `seo-aeo/SKILL.md`.
- Replacement behavior creates a backup for an existing target.
- Validation script passes locally.
**Verification commands:**
- `bash -n scripts/install.sh scripts/uninstall.sh scripts/validate.sh`
- `python3 -m unittest tests/test_profile_csv.py tests/test_repo_inventory.py tests/test_install_scripts.py`
- `node --test tests/test_external_tools.mjs`
- `CLAUDE_SKILLS_DIR="$(mktemp -d)" scripts/install.sh --dry-run`
- `tmp="$(mktemp -d)"; CLAUDE_SKILLS_DIR="$tmp" scripts/install.sh; test -f "$tmp/seo-aeo/SKILL.md"`
- `scripts/validate.sh`
**Manual validation:**
- Inspect install/uninstall scripts for exact-target deletion/copy safeguards.
**Risks:**
- Unsafe shell operations could delete broader config. Mitigate with exact target checks, quoted paths, and tests. Research refs: ITEM-pitfalls-1, ITEM-pitfalls-9.
**Out of scope for this step:**
- Mutating the actual `~/.claude/skills` directory; real install happens after docs/CI and final validation.

### Step 3: Add public repository docs and community health files
**Goal:** Make the repository understandable and safe for public users and contributors.
**Why now:** Docs should reference actual validated scripts from Step 2 and public policy decisions from questioning.
**Dependencies:** Steps 1-2.
**Files:**
- Create `README.md`
- Create `LICENSE`
- Create `CONTRIBUTING.md`
- Create `SECURITY.md`
- Create `SUPPORT.md`
- Create `CODE_OF_CONDUCT.md`
- Create `.github/PULL_REQUEST_TEMPLATE.md`
- Create `.github/ISSUE_TEMPLATE/bug_report.yml`
- Create `.github/ISSUE_TEMPLATE/feature_request.yml`
- Create `.github/ISSUE_TEMPLATE/config.yml`
- Potentially create `docs/USAGE.md` and `docs/MAINTAINING.md` if README would become too long
**Existing code to inspect first:**
- `SKILL.md` and workflows for accurate capability descriptions
- `scripts/install.sh`, `scripts/validate.sh`
- Existing examples and eval checklist
- MIT license wording requirements
**Implementation plan:**
1. Write README for `cj-vana/seoskill` covering what the skill does, safety model, install, validate, usage modes, helper scripts, data privacy, and no-guarantee SEO/AEO caveats.
2. Add MIT license with appropriate copyright holder/year.
3. Add CONTRIBUTING with setup, validation, tests, docs expectations, no real private analytics exports in issues/tests, and review expectations.
4. Add SECURITY and SUPPORT using GitHub-first reporting language and warning against posting secrets/private exports publicly.
5. Add CODE_OF_CONDUCT suitable for a public repository.
6. Add issue templates and PR template that allow attachments but warn against secrets/raw analytics/customer data.
7. Ensure all README commands are commands the repo actually supports.
**Contracts and interfaces:**
- README install command must use `scripts/install.sh` and validation must use `scripts/validate.sh`.
- Public docs must not promise rankings, AI citations, or live crawl behavior.
- Issue templates may allow attachments but must warn about sensitive data.
**State/data changes:**
- Adds public docs/community files.
**Edge cases:**
- Docs should not claim GitHub repo exists beyond `cj-vana/seoskill` identity if no remote push has happened yet.
- License/content filter issues may require Bash heredoc fallback if Write is blocked.
- Code of conduct/security templates must be concise and project-appropriate.
**Acceptance criteria:**
- Public users can understand install, validation, and usage without reading Forge artifacts.
- Docs clearly state no raw/private data should be posted publicly.
- README references only commands that pass locally.
**Verification commands:**
- `test -f README.md && test -f LICENSE && test -f CONTRIBUTING.md && test -f SECURITY.md && test -f SUPPORT.md`
- `python3 - <<'PY'
from pathlib import Path
for path in ['README.md','CONTRIBUTING.md','SECURITY.md','.github/PULL_REQUEST_TEMPLATE.md']:
    text = Path(path).read_text()
    assert 'scripts/validate.sh' in text or path == 'SECURITY.md', path
PY`
- `scripts/validate.sh`
**Manual validation:**
- Read README cold and verify it is accurate, not overpromising, and privacy-safe.
**Risks:**
- Public docs can normalize unsafe sharing of analytics exports. Mitigate with repeated clear warnings and synthetic-only examples. Research refs: ITEM-pitfalls-4, ITEM-pitfalls-11.
**Out of scope for this step:**
- GitHub repo creation, push, releases, or plugin marketplace docs beyond future-work mention.

### Step 4: Add strict CI and repository readiness configuration
**Goal:** Add GitHub Actions and repo automation/configuration for public-readiness checks.
**Why now:** CI should validate the docs/scripts/code assembled in the earlier steps.
**Dependencies:** Steps 1-3.
**Files:**
- Create `.github/workflows/ci.yml`
- Create `.github/dependabot.yml`
- Create `.editorconfig`
- Potentially create `.markdownlint.json` or similar if using markdownlint
- Potentially create `pyproject.toml` for Ruff if CI/local lint uses it
**Existing code to inspect first:**
- `scripts/validate.sh`
- Tests and helper scripts
- README commands
- Current repository file types
**Implementation plan:**
1. Add CI workflow with least-privilege `permissions: contents: read`.
2. Run Python tests, Node tests, helper smoke checks, installer dry-run/temp install validation, and docs/public-file checks.
3. Add lint jobs or steps for Ruff and ShellCheck/markdownlint where practical, installing tools in CI but not running live SEO/external crawls.
4. Add Dependabot for GitHub Actions updates.
5. Add `.editorconfig` and lint config as needed.
6. Ensure CI references `scripts/validate.sh` so local and CI checks stay aligned.
7. Avoid secrets, live crawls, paid SEO tools, or public network audits in CI.
**Contracts and interfaces:**
- CI is GitHub Actions for public repo `cj-vana/seoskill`.
- CI may install validation tools but must not run external SEO crawls or `external_tools.mjs run --execute`.
- CI must use `CLAUDE_SKILLS_DIR` temp override for installer tests.
**State/data changes:**
- Adds CI and repository config files.
**Edge cases:**
- ShellCheck may not exist locally; CI can install it, while local validation should degrade or skip with a clear message.
- Markdown lint may be noisy; configure it to fit existing docs rather than failing on reasonable project style.
- GitHub Actions versions should be stable and maintainable.
**Acceptance criteria:**
- CI workflow exists and is least-privilege.
- CI calls the canonical validation script and install dry-run/temp install paths.
- No CI step executes live Lighthouse/crawler/external SEO tools.
**Verification commands:**
- `python3 - <<'PY'
from pathlib import Path
ci = Path('.github/workflows/ci.yml').read_text()
assert 'permissions:' in ci
assert 'contents: read' in ci
assert 'scripts/validate.sh' in ci
assert '--execute' not in ci
PY`
- `scripts/validate.sh`
- `git diff --check`
**Manual validation:**
- Read CI workflow and confirm it would be safe for public PRs.
**Risks:**
- Public CI can expose secrets or run unsafe commands on PRs. Mitigate with no secrets, least privilege, no `pull_request_target`, and no live external tool execution. Research refs: ITEM-pitfalls-7, ITEM-pitfalls-8.
**Out of scope for this step:**
- Actually pushing to GitHub or running remote CI.

### Step 5: Perform actual local installation and final public-readiness review
**Goal:** Validate the finished package, install the skill on this machine, run final checks, and stop before network-visible GitHub actions unless separately approved.
**Why now:** The repo should only be installed and declared public-ready after docs, scripts, tests, and CI config are complete.
**Dependencies:** Steps 1-4.
**Files:**
- May update `README.md` or `scripts/*` if install validation reveals drift
- `.forge/steps/step-5-plan.md`
- `.forge/reviews/claude-step-5.json`
- `.forge/reviews/final-claude-review.json`
**Existing code to inspect first:**
- `scripts/install.sh`
- `scripts/validate.sh`
- `README.md`
- Target install path state under `~/.claude/skills/seo-aeo` using safe listing/checking
**Implementation plan:**
1. Run the full local validation suite via `scripts/validate.sh`.
2. Run installer dry-run against the real default target and inspect whether an existing install will be backed up.
3. Perform the actual user-level installation using `scripts/install.sh` after dry-run succeeds, respecting backup-and-replace behavior.
4. Verify installed `~/.claude/skills/seo-aeo/SKILL.md` exists and key files match the source package.
5. Run a final repository cleanliness/public-boundary check: no generated `.seo-aeo/`, caches, backups, or private artifacts staged.
6. Run final Forge review on the whole project.
7. Present public GitHub creation/push as a separate explicit approval option, not an automatic action.
**Contracts and interfaces:**
- Actual install target defaults to `$HOME/.claude/skills/seo-aeo`.
- Any previous install is backed up by installer before replacement.
- No network-visible GitHub actions happen without new user approval.
**State/data changes:**
- Mutates local user-level Claude skills directory by installing `seo-aeo`.
- May create a timestamped backup of a prior installed `seo-aeo` skill.
**Edge cases:**
- Existing user install missing or divergent.
- Destination parent directory missing.
- File permissions prevent install.
- Backup creation failure should abort before replacement.
**Acceptance criteria:**
- Skill is installed at user level and `SKILL.md` is present.
- Source and installed required files match for the package.
- Full validation passes after install.
- Final Forge review approves.
- Working tree contains only intended committed changes.
**Verification commands:**
- `scripts/validate.sh`
- `scripts/install.sh --dry-run`
- `scripts/install.sh`
- `test -f "$HOME/.claude/skills/seo-aeo/SKILL.md"`
- `diff -qr .claude/skills/seo-aeo "$HOME/.claude/skills/seo-aeo"`
- `git status --short`
**Manual validation:**
- Confirm `/seo-aeo` should be discoverable by Claude Code from the user-level skill path after restart/reload as applicable.
**Risks:**
- Actual install mutates user-level configuration. Mitigate with dry-run, exact target, and backup-and-replace behavior chosen by the user. Research refs: ITEM-pitfalls-1, ITEM-pitfalls-9.
**Out of scope for this step:**
- Creating a public GitHub repository, pushing commits, tagging releases, or publishing plugin/marketplace metadata without separate approval.

## Cross-Step Integration Checks
- Verify `.claude/skills/seo-aeo/` remains the canonical source and is not duplicated in docs/scripts.
- Verify installer, README, CI, and tests all agree on `~/.claude/skills/seo-aeo` and `CLAUDE_SKILLS_DIR` behavior.
- Verify no docs or CI command runs live external SEO tools or `run --execute`.
- Verify public docs preserve analysis-first, evidence-gated, approval-gated behavior and do not promise rankings or AI citations.
- Verify issue templates and contribution docs warn against posting secrets/private analytics data even though attachments are allowed.
- Verify `.gitignore` excludes generated/private artifacts while allowing source docs/config/tests.
- Verify old `.forge.bak.*`, `.pytest_cache`, `tests/__pycache__`, `.seo-aeo/`, and dist outputs are not staged.
- Verify local install copies the exact skill package and not Forge/test/private files.

## Testing Strategy
- Use Python `unittest` for Python helper and install-script tests.
- Use Node built-in `node:test` for external tool planner tests.
- Use shell syntax checks and ShellCheck when available for install/validate scripts.
- Use `scripts/validate.sh` as the canonical local and CI validation contract.
- Use temporary `CLAUDE_SKILLS_DIR` directories for installer behavior tests.
- Use final dry-run and actual install verification for the requested machine-level install.
- Use Forge per-step Claude reviews plus a final Forge review for plan alignment and integration.

## Out of Scope
- Creating, pushing, or configuring a public GitHub repository without separate approval.
- Publishing a GitHub Release, package artifact, or plugin marketplace listing.
- Adding plugin/marketplace metadata for v1.
- Running live Lighthouse, crawlers, Ahrefs, Semrush, GA4, GSC API, or external site checks in CI/install.
- Including real analytics/search/customer exports or generated `.seo-aeo/runs` artifacts in the public repo.
