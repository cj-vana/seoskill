# Architecture Research: Public Claude Code `seo-aeo` Skill Repository

Project: package the existing `.claude/skills/seo-aeo/` skill for user-level installation on macOS and prepare the workspace as a public-ready repository without changing the skill's analysis-first, approval-gated behavior.

Checked: 2026-05-05

### ITEM-architecture-1: Keep `.claude/skills/seo-aeo/` as the canonical skill source

- **Recommendation:** Treat `/Users/cjvana/Documents/GitHub/seoskill/.claude/skills/seo-aeo/` as the source of truth for the standalone skill. Keep `SKILL.md`, `workflows/`, `reference/`, `templates/`, `examples/`, and helper `scripts/` inside that skill directory. Put repository governance, CI, packaging scripts, and tests at the repository root instead of inside the skill.
- **Rationale:** Claude Code standalone skills are directories with a required `SKILL.md` and optional supporting files. The current codebase already matches this model and tests reference scripts in that path. Keeping the skill self-contained makes direct user-level install a simple copy to `~/.claude/skills/seo-aeo/`, while avoiding pollution of the skill runtime with public-repo maintenance files.
- **Confidence:** HIGH
- **Source:** Official docs + codebase — https://code.claude.com/docs/en/skills; `/Users/cjvana/Documents/GitHub/seoskill/.claude/skills/seo-aeo/SKILL.md`
- **Checked:** 2026-05-05
- **Alternatives rejected:** Do not move the canonical skill to a generic top-level `src/` directory; Claude Code will not discover that as a standalone skill. Do not put README/community docs inside the skill directory; those are repository assets, not runtime skill assets.

### ITEM-architecture-2: Add a thin user-level install/update/uninstall layer under `scripts/`

- **Recommendation:** Add top-level install scripts such as `scripts/install.sh`, `scripts/update.sh`, and `scripts/uninstall.sh` that copy or sync `.claude/skills/seo-aeo/` to `~/.claude/skills/seo-aeo/`. The installer should: resolve repo root, verify `SKILL.md` exists, create `~/.claude/skills`, back up an existing install, use `rsync --delete` or equivalent to avoid stale files, preserve executable bits for helper scripts, and print a post-install verification command.
- **Rationale:** The install target for this project is user-level Claude skills, and Claude Code loads personal skills from `~/.claude/skills/<skill-name>/SKILL.md`. A deterministic local installer is simpler and safer than requiring users to hand-copy nested directories. Keeping install/update scripts outside `.claude/` prevents them from becoming implicit skill context.
- **Confidence:** HIGH
- **Source:** Official docs — https://code.claude.com/docs/en/skills
- **Checked:** 2026-05-05
- **Alternatives rejected:** Do not require project-scope installation only; the stated target is user-level availability across local repos. Do not implement update as blind `cp -R` over the destination; it can leave deleted workflow/reference files behind.

### ITEM-architecture-3: Make the repository plugin-marketplace-compatible without duplicating the skill

- **Recommendation:** If public distribution through Claude Code plugins is desired, add a plugin manifest inside the existing skill directory and a marketplace manifest at repo root:
  - `.claude/skills/seo-aeo/.claude-plugin/plugin.json` with `name`, `description`, `repository`, `license`, keywords, and `skills: "./"` so the plugin root is the skill folder itself.
  - `.claude-plugin/marketplace.json` at repository root listing `seo-aeo` with `source: "./.claude/skills/seo-aeo"`.
  Validate with `claude plugin validate .` before advertising plugin installation.
- **Rationale:** Claude Code plugins are recommended for community distribution, versioned releases, and marketplace installation. The plugin reference supports custom skill paths and explicitly allows a skill path that points at a directory containing `SKILL.md` directly, using the skill frontmatter `name` for invocation. This architecture avoids maintaining two copies of the skill while still supporting direct `~/.claude/skills` installation and marketplace-based installation.
- **Confidence:** MEDIUM
- **Source:** Official docs — https://code.claude.com/docs/en/plugins-reference; https://code.claude.com/docs/en/plugin-marketplaces
- **Checked:** 2026-05-05
- **Alternatives rejected:** Do not create a second committed copy under `plugins/seo-aeo/skills/seo-aeo/`; duplication will drift. Do not rely on symlinks from a plugin directory back into `.claude/skills`; installed plugins are copied to a cache and path references outside the plugin directory are fragile.

### ITEM-architecture-4: Use a validation script as the contract between packaging, CI, and releases

- **Recommendation:** Add `scripts/validate.sh` as the single local/CI entrypoint. It should run, in order: skill file presence checks, frontmatter/Markdown sanity checks, executable-bit checks for helper scripts if needed, Python tests (`python -m unittest discover -s tests -p 'test_*.py'`), Node tests (`node --test tests/test_external_tools.mjs`), and `claude plugin validate .` when the `claude` CLI is available. The script should skip Claude-specific validation with a clear warning if Claude Code is not installed in CI.
- **Rationale:** The existing tests already cover the CSV profiler hardening and helper script behavior. A single validation command prevents README, CI, and release checklists from drifting. Claude Code provides `claude plugin validate` to check plugin JSON, skill/agent/command frontmatter, and hook JSON syntax/schema errors.
- **Confidence:** HIGH
- **Source:** Official docs + codebase — https://code.claude.com/docs/en/plugins-reference; `/Users/cjvana/Documents/GitHub/seoskill/tests/test_profile_csv.py`; `/Users/cjvana/Documents/GitHub/seoskill/tests/test_external_tools.mjs`; `/Users/cjvana/Documents/GitHub/seoskill/tests/test_repo_inventory.py`
- **Checked:** 2026-05-05
- **Alternatives rejected:** Do not make CI depend on an interactive Claude Code session. Do not scatter test commands only across README prose; contributors need one reproducible command.

### ITEM-architecture-5: Split CI into deterministic Python, Node, and repository-validation checks

- **Recommendation:** Add `.github/workflows/ci.yml` with `permissions: contents: read`, triggers on `push` and `pull_request`, and GitHub-hosted Ubuntu runners. Use `actions/checkout`, `actions/setup-python@v5`, and `actions/setup-node@v4`. Test Python helper scripts on at least Python 3.11 and 3.13; test Node helper scripts on Node 20 and 22 or the documented supported range. Run `scripts/validate.sh` or equivalent explicit commands in CI.
- **Rationale:** The repository has both Python and Node helper scripts and no evidence of external runtime dependencies. GitHub recommends `setup-python` and `setup-node` for language setup and using the same commands that are run locally. Public repositories should keep default workflow token permissions read-only unless write access is required.
- **Confidence:** HIGH
- **Source:** Official docs — https://docs.github.com/en/actions/use-cases-and-examples/building-and-testing/building-and-testing-python; https://docs.github.com/en/actions/use-cases-and-examples/building-and-testing/building-and-testing-nodejs; https://docs.github.com/en/actions/security-for-github-actions/security-guides/security-hardening-for-github-actions
- **Checked:** 2026-05-05
- **Alternatives rejected:** Do not use self-hosted runners for this public repository. Do not use `pull_request_target` for normal tests. Do not grant write-token permissions just to run unit tests.

### ITEM-architecture-6: Keep generated SEO/AEO run artifacts out of the public package

- **Recommendation:** Add top-level `.gitignore` rules for `.seo-aeo/`, local analytics/crawler exports, temporary install backups, Python caches, Node caches, and Claude local settings such as `.claude/settings.local.json` if present. Keep tests fixtures intentionally small and synthetic under `tests/fixtures/`.
- **Rationale:** The skill is designed to analyze private repositories and SEO/analytics exports. Public package contents should include skill code, templates, examples, and synthetic fixtures only. The current `SKILL.md` explicitly warns that raw query/URL/export values may contain sensitive analytics or commercial data and should not be casually committed.
- **Confidence:** HIGH
- **Source:** Codebase + official docs — `/Users/cjvana/Documents/GitHub/seoskill/.claude/skills/seo-aeo/SKILL.md`; https://code.claude.com/docs/en/claude-directory
- **Checked:** 2026-05-05
- **Alternatives rejected:** Do not commit `.seo-aeo/runs/` outputs from fictional-project testing. Do not include real GSC/GA4/Screaming Frog exports in public fixtures.

### ITEM-architecture-7: Put public-facing documentation at the root and deeper usage docs under `docs/`

- **Recommendation:** Use this docs structure:
  - `README.md` — what the skill does, install quickstart, invocation modes, safety model, test command, support links.
  - `docs/installation.md` — direct user install, update, uninstall, and optional plugin/marketplace install if enabled.
  - `docs/usage.md` — mode examples for `audit`, `technical`, `csv`, `aeo`, `content`, and `implement`.
  - `docs/development.md` — repository layout, local validation, tests, release process.
  - `docs/security-and-privacy.md` or `SECURITY.md` — analytics export handling and responsible disclosure.
  Keep skill examples under `.claude/skills/seo-aeo/examples/` because Claude may load them as runtime guidance; keep contributor-oriented explanations under `docs/`.
- **Rationale:** GitHub community profiles expect README, license, contributing, security, and templates to make a public project usable and safe. Separating runtime examples from repository documentation prevents Claude from loading contributor process details as skill guidance.
- **Confidence:** HIGH
- **Source:** GitHub docs + official Claude docs — https://docs.github.com/en/communities/setting-up-your-project-for-healthy-contributions/about-community-profiles-for-public-repositories; https://code.claude.com/docs/en/skills
- **Checked:** 2026-05-05
- **Alternatives rejected:** Do not make `.claude/skills/seo-aeo/SKILL.md` double as the public README. Do not place contributor guidance in skill reference files unless Claude should actually follow it during SEO/AEO work.

### ITEM-architecture-8: Add GitHub community files under root and `.github/`

- **Recommendation:** Add `LICENSE`, `CONTRIBUTING.md`, `CODE_OF_CONDUCT.md`, `SECURITY.md`, `SUPPORT.md`, `.github/ISSUE_TEMPLATE/bug_report.yml`, `.github/ISSUE_TEMPLATE/feature_request.yml`, `.github/ISSUE_TEMPLATE/skill_behavior.yml`, `.github/pull_request_template.md`, and optionally `.github/dependabot.yml` if dependencies are later added. Issue templates should ask for Claude Code version, install method, operating system, invocation mode, expected behavior, actual behavior, and whether private SEO/analytics data has been redacted.
- **Rationale:** Public users need clear contribution and vulnerability reporting paths. Skill-specific issue templates reduce accidental disclosure of private analytics exports and make reproductions actionable.
- **Confidence:** HIGH
- **Source:** GitHub docs — https://docs.github.com/en/communities/setting-up-your-project-for-healthy-contributions/about-community-profiles-for-public-repositories
- **Checked:** 2026-05-05
- **Alternatives rejected:** Do not rely only on GitHub Discussions or ad hoc issue text for support. Do not ask users to paste full private CSV exports into public issues.

### ITEM-architecture-9: Release with explicit local validation before any network-visible action

- **Recommendation:** Add a `RELEASE.md` or release section in `docs/development.md` with this gate: run `scripts/validate.sh`; install to a temporary or actual user skill path; open Claude Code and verify `/seo-aeo help` appears; validate plugin metadata if present; review `git status` for private artifacts; update `CHANGELOG.md`; then ask the maintainer before creating a GitHub repository, pushing commits/tags, or publishing a release.
- **Rationale:** The project constraint explicitly requires confirmation before network-visible actions. Claude Code plugin versioning depends on either explicit `version` fields or git commit SHAs, so release steps need to say whether a version bump is required. A pre-publish privacy review is necessary because SEO/analytics artifacts are easy to commit accidentally.
- **Confidence:** HIGH
- **Source:** Project constraints + official docs — `/Users/cjvana/Documents/GitHub/seoskill/.forge/PROJECT.md`; https://code.claude.com/docs/en/plugins-reference
- **Checked:** 2026-05-05
- **Alternatives rejected:** Do not auto-create a public GitHub repo or push tags from packaging scripts. Do not bump a plugin `version` without documenting it in a changelog if explicit versioning is used.

### ITEM-architecture-10: Prefer commit-SHA plugin versioning until the public release cadence is real

- **Recommendation:** If plugin distribution is added during this packaging phase, omit `version` from plugin and marketplace manifests at first, or explicitly document that every released change must bump the manifest version. For a small public skill under active iteration, prefer commit-SHA version resolution initially; switch to explicit SemVer once stable release notes and tags are maintained.
- **Rationale:** Claude Code resolves plugin versions from `plugin.json`, then marketplace entry, then git commit SHA. If a static `version` is set and not bumped, users will not receive updates even when new commits are pushed. Commit-SHA versioning reduces release-process mistakes while the project is being hardened.
- **Confidence:** HIGH
- **Source:** Official docs — https://code.claude.com/docs/en/plugins-reference; https://code.claude.com/docs/en/plugin-marketplaces
- **Checked:** 2026-05-05
- **Alternatives rejected:** Do not set `version: 1.0.0` as decoration and forget it. Do not set conflicting versions in both `plugin.json` and `marketplace.json`; `plugin.json` silently wins.

### ITEM-architecture-11: Keep tool permissions conservative and document approval gates as architecture

- **Recommendation:** Keep `SKILL.md` free of broad `allowed-tools` unless a very narrow, audited tool preapproval is required. Document in README and `docs/security-and-privacy.md` that the skill asks before writing artifacts, reading large/private exports, running helper scripts on user data, running ephemeral installs/crawls, editing repo files, or using external services.
- **Rationale:** Claude Code `allowed-tools` pre-approves tools while a skill is active; it does not restrict all other tools. Public users need to trust that this SEO/AEO skill will not silently mutate repos, run network crawls, or expose private analytics. The existing skill already encodes these side-effect rules, so packaging should preserve and advertise them.
- **Confidence:** HIGH
- **Source:** Official docs + codebase — https://code.claude.com/docs/en/skills; `/Users/cjvana/Documents/GitHub/seoskill/.claude/skills/seo-aeo/SKILL.md`
- **Checked:** 2026-05-05
- **Alternatives rejected:** Do not add `allowed-tools: Bash(*)`, broad write permissions, or automatic network crawls to improve convenience. Do not hide the privacy model only inside the skill prompt.

### ITEM-architecture-12: Use a top-level repository inventory test to enforce package boundaries

- **Recommendation:** Add or extend repository tests to assert required public files exist, runtime skill files are present, install/validation scripts are executable, forbidden generated artifacts are absent, and no real-looking private export files are committed outside `tests/fixtures/`. This can live as `tests/test_repo_inventory.py` or a new `tests/test_public_package.py`.
- **Rationale:** Public readiness is a structural property, not just documentation. A package-boundary test catches regressions such as moving skill scripts, forgetting `LICENSE`, committing `.seo-aeo` outputs, or shipping install scripts without executable permissions.
- **Confidence:** MEDIUM
- **Source:** Codebase + GitHub docs — `/Users/cjvana/Documents/GitHub/seoskill/tests/test_repo_inventory.py`; https://docs.github.com/en/communities/setting-up-your-project-for-healthy-contributions/about-community-profiles-for-public-repositories
- **Checked:** 2026-05-05
- **Alternatives rejected:** Do not rely on manual pre-release review alone. Do not overfit inventory tests to every optional docs file before the maintainer chooses final public scope.

## Recommended Repository Layout

```text
seoskill/
├── .claude/
│   └── skills/
│       └── seo-aeo/                 # canonical standalone skill source
│           ├── .claude-plugin/       # optional plugin manifest for marketplace compatibility
│           │   └── plugin.json
│           ├── SKILL.md
│           ├── workflows/
│           ├── reference/
│           ├── templates/
│           ├── examples/
│           └── scripts/
├── .claude-plugin/                   # optional marketplace catalog, not skill runtime
│   └── marketplace.json
├── .github/
│   ├── workflows/ci.yml
│   ├── ISSUE_TEMPLATE/
│   └── pull_request_template.md
├── docs/
│   ├── installation.md
│   ├── usage.md
│   ├── development.md
│   └── security-and-privacy.md
├── scripts/
│   ├── install.sh
│   ├── update.sh
│   ├── uninstall.sh
│   └── validate.sh
├── tests/
│   ├── fixtures/                     # synthetic only
│   ├── test_profile_csv.py
│   ├── test_repo_inventory.py
│   └── test_external_tools.mjs
├── README.md
├── LICENSE
├── CONTRIBUTING.md
├── CODE_OF_CONDUCT.md
├── SECURITY.md
├── SUPPORT.md
├── CHANGELOG.md
└── .gitignore
```

## Confidence Summary

| Item ID | Level | Source Type | URL/Reference |
|---------|-------|-------------|---------------|
| ITEM-architecture-1 | HIGH | Official docs + codebase | https://code.claude.com/docs/en/skills; /Users/cjvana/Documents/GitHub/seoskill/.claude/skills/seo-aeo/SKILL.md |
| ITEM-architecture-2 | HIGH | Official docs | https://code.claude.com/docs/en/skills |
| ITEM-architecture-3 | MEDIUM | Official docs | https://code.claude.com/docs/en/plugins-reference; https://code.claude.com/docs/en/plugin-marketplaces |
| ITEM-architecture-4 | HIGH | Official docs + codebase | https://code.claude.com/docs/en/plugins-reference; /Users/cjvana/Documents/GitHub/seoskill/tests/test_profile_csv.py; /Users/cjvana/Documents/GitHub/seoskill/tests/test_external_tools.mjs; /Users/cjvana/Documents/GitHub/seoskill/tests/test_repo_inventory.py |
| ITEM-architecture-5 | HIGH | Official docs | https://docs.github.com/en/actions/use-cases-and-examples/building-and-testing/building-and-testing-python; https://docs.github.com/en/actions/use-cases-and-examples/building-and-testing/building-and-testing-nodejs; https://docs.github.com/en/actions/security-for-github-actions/security-guides/security-hardening-for-github-actions |
| ITEM-architecture-6 | HIGH | Codebase + official docs | /Users/cjvana/Documents/GitHub/seoskill/.claude/skills/seo-aeo/SKILL.md; https://code.claude.com/docs/en/claude-directory |
| ITEM-architecture-7 | HIGH | GitHub docs + official Claude docs | https://docs.github.com/en/communities/setting-up-your-project-for-healthy-contributions/about-community-profiles-for-public-repositories; https://code.claude.com/docs/en/skills |
| ITEM-architecture-8 | HIGH | GitHub docs | https://docs.github.com/en/communities/setting-up-your-project-for-healthy-contributions/about-community-profiles-for-public-repositories |
| ITEM-architecture-9 | HIGH | Project constraints + official docs | /Users/cjvana/Documents/GitHub/seoskill/.forge/PROJECT.md; https://code.claude.com/docs/en/plugins-reference |
| ITEM-architecture-10 | HIGH | Official docs | https://code.claude.com/docs/en/plugins-reference; https://code.claude.com/docs/en/plugin-marketplaces |
| ITEM-architecture-11 | HIGH | Official docs + codebase | https://code.claude.com/docs/en/skills; /Users/cjvana/Documents/GitHub/seoskill/.claude/skills/seo-aeo/SKILL.md |
| ITEM-architecture-12 | MEDIUM | Codebase + GitHub docs | /Users/cjvana/Documents/GitHub/seoskill/tests/test_repo_inventory.py; https://docs.github.com/en/communities/setting-up-your-project-for-healthy-contributions/about-community-profiles-for-public-repositories |
