# Prior Art Research: Public Claude Code Skill Repository Readiness

Project context: package the existing `seo-aeo` Claude Code skill for local user-level installation and public GitHub-style repository readiness, while preserving approval-gated, evidence-grounded SEO/AEO behavior.

### ITEM-prior-art-1: Official Claude Code Skills documentation

- **URL:** https://code.claude.com/docs/en/skills
- **What it does well:** Defines the canonical Claude Code skill structure: each skill is a directory with required `SKILL.md`; personal/user skills live at `~/.claude/skills/<skill-name>/SKILL.md`; project skills live at `.claude/skills/<skill-name>/SKILL.md`; plugin skills live at `<plugin>/skills/<skill-name>/SKILL.md`. It also documents frontmatter fields (`description`, `name`, `disable-model-invocation`, `allowed-tools`, `context`, etc.), supporting files, `${CLAUDE_SKILL_DIR}` for bundled scripts, direct invocation with `/skill-name`, live change detection, and troubleshooting.
- **What it lacks:** It is a product reference, not a public repository checklist. It does not prescribe README, license, contribution, CI, issue templates, or release conventions for a standalone skill repo.
- **What we can learn:** Keep `.claude/skills/seo-aeo/SKILL.md` as the source-of-truth for the existing project skill and add a user-level installer that copies/syncs it to `~/.claude/skills/seo-aeo/`. Any bundled helper scripts should be referenced via `${CLAUDE_SKILL_DIR}` rather than relative paths from the caller’s repo. Avoid broad `allowed-tools`; preserve approval-gated behavior by not pre-approving external or write tools unless there is a narrow, documented reason.
- **License:** N/A
- **Confidence:** HIGH
- **Source:** Official docs — https://code.claude.com/docs/en/skills
- **Checked:** 2026-05-05

### ITEM-prior-art-2: Official Claude Code plugin and marketplace documentation

- **URL:** https://code.claude.com/docs/en/plugins and https://code.claude.com/docs/en/plugin-marketplaces
- **What it does well:** Establishes when to use standalone `.claude/` skills versus plugins. Standalone skills are best for personal/project workflows and use short names like `/seo-aeo`; plugins are best for community/team distribution, versioned releases, marketplaces, and namespaced commands like `/plugin-name:skill`. Marketplace distribution uses `.claude-plugin/marketplace.json`, with required top-level `name`, `owner`, and `plugins`; each plugin entry requires `name` and `source`. It documents local testing via `claude --plugin-dir ./my-plugin`, marketplace validation via `claude plugin validate .`, GitHub marketplace install commands, cache behavior, and version resolution.
- **What it lacks:** Plugin distribution adds namespace and marketplace complexity that may be unnecessary for a single-skill repo whose immediate requirement is user-level installation. Marketplace setup also becomes network-visible once pushed/shared, which must be approval-gated for this project.
- **What we can learn:** Prepare plugin/marketplace metadata as optional public distribution infrastructure, but make the primary install path a local user-level installer. If adding marketplace support, use `.claude-plugin/marketplace.json`, keep plugin component directories outside `.claude-plugin/`, and either omit explicit plugin `version` to use commit SHA updates or document a release process that bumps the version every release.
- **License:** N/A
- **Confidence:** HIGH
- **Source:** Official docs — https://code.claude.com/docs/en/plugins; https://code.claude.com/docs/en/plugin-marketplaces
- **Checked:** 2026-05-05

### ITEM-prior-art-3: Anthropic `anthropics/skills` repository

- **URL:** https://github.com/anthropics/skills
- **What it does well:** Provides the clearest official public example of an Agent Skills repository. It uses `skills/`, `spec/`, and `template/`; describes each skill as self-contained with `SKILL.md`; includes a minimal `template/SKILL.md`; groups installable skill sets through `.claude-plugin/marketplace.json`; and gives concrete Claude Code marketplace commands such as `/plugin marketplace add anthropics/skills` and `/plugin install example-skills@anthropic-agent-skills`.
- **What it lacks:** The visible repository guidance is stronger on skill examples than on conventional open-source community health. CI/test details were not obvious from the fetched pages, and the repository has mixed licensing/availability for some document skills.
- **What we can learn:** Copy the simple public shape: README first, skill folder(s), template/example, marketplace metadata if distribution is desired, and explicit install/use examples. For this repo, include a root `LICENSE` and avoid mixed license ambiguity. A single-skill package should be easier to trust than a large catalog: document exactly what the SEO/AEO skill can and cannot do, including the “no invented metrics” rule.
- **License:** Many skills Apache-2.0; some document skills source-available; verify per folder before reuse.
- **Confidence:** HIGH
- **Source:** GitHub repo / Official Anthropic example — https://github.com/anthropics/skills
- **Checked:** 2026-05-05

### ITEM-prior-art-4: Agent Skills open standard

- **URL:** https://agentskills.io
- **What it does well:** Defines a cross-agent format: a skill is a folder containing `SKILL.md` with at least `name` and `description`, plus optional `scripts/`, `references/`, `assets/`, templates, and other resources. It frames skills around progressive disclosure: agents first see name/description, then load full `SKILL.md`, then load supporting files or execute scripts as needed.
- **What it lacks:** The overview is intentionally format-level and does not cover Claude Code-specific permission behavior, user-level install paths, plugin marketplaces, or GitHub repository hygiene.
- **What we can learn:** Keep the skill portable by following the `SKILL.md` convention and placing durable reference material in supporting files instead of bloating `SKILL.md`. The README should state Claude Code is the primary target but that the skill follows the Agent Skills folder convention where practical.
- **License:** N/A for the website/standard overview.
- **Confidence:** HIGH
- **Source:** Official standard site — https://agentskills.io
- **Checked:** 2026-05-05

### ITEM-prior-art-5: Posit `posit-dev/skills`

- **URL:** https://github.com/posit-dev/skills
- **What it does well:** Shows a credible public skill collection with domain/category packaging, `README.md`, `CONTRIBUTING.md`, `CLAUDE.md`, `LICENSE`, `.claude-plugin`, and multiple install paths. It documents Claude Code marketplace installation (`/plugin marketplace add posit-dev/skills`, `/plugin install r-lib@posit-dev-skills`), `npx skills add posit-dev/skills`, and manual copying into the Claude Code skills directory.
- **What it lacks:** CI/testing details were not visible in the fetched page. Some category/top-level skill boundaries appear potentially confusing.
- **What we can learn:** Offer multiple install paths, but keep them ordered by recommended use. For this project: (1) local user-level install script, (2) manual copy fallback, (3) optional Claude Code marketplace/plugin path for public use. Avoid category complexity for a single `seo-aeo` skill.
- **License:** MIT
- **Confidence:** MEDIUM
- **Source:** GitHub repo — https://github.com/posit-dev/skills
- **Checked:** 2026-05-05

### ITEM-prior-art-6: Hugging Face `huggingface/skills`

- **URL:** https://github.com/huggingface/skills
- **What it does well:** Demonstrates a multi-agent public skill repo with `skills/`, `SKILL.md` files, `.claude-plugin/marketplace.json`, and install instructions for Claude Code, Codex, Gemini CLI, and Cursor. The README reportedly lists individual skills and links to each `SKILL.md`; CI checks skill names/paths against marketplace metadata; and `scripts/publish.sh` regenerates/validates generated metadata.
- **What it lacks:** No releases were visible, and detailed CI commands were not exposed in the fetched content.
- **What we can learn:** Validate that every advertised install path maps to an actual skill directory. For `seo-aeo`, add a validation script/test that checks `SKILL.md` frontmatter, expected helper-script paths, marketplace metadata paths if present, and installation script idempotency.
- **License:** Apache-2.0
- **Confidence:** MEDIUM
- **Source:** GitHub repo — https://github.com/huggingface/skills
- **Checked:** 2026-05-05

### ITEM-prior-art-7: `secondsky/claude-skills`

- **URL:** https://github.com/secondsky/claude-skills
- **What it does well:** Shows a large Claude Code-oriented marketplace-first repo. It includes `.claude-plugin`, `.github`, `commands`, `docs`, `plugins`, `schemas`, `scripts`, `templates`, `README.md`, `MARKETPLACE.md`, `CHANGELOG.md`, `PROJECT_STRUCTURE.md`, `LICENSE`, and `package.json`. It supports marketplace install (`/plugin marketplace add https://github.com/secondsky/claude-skills`), individual plugin install, and script-based local installs (`./scripts/install-all.sh`, `./scripts/install-skill.sh <name>`). It mentions JSON schema validation and sync scripts.
- **What it lacks:** Large catalogs risk inconsistent quality and skill-description context pressure. Detailed CI workflows were not visible in the fetched page.
- **What we can learn:** Use scripts for local install and validation, but do not bulk-install or over-package. For a single SEO/AEO skill, prefer `scripts/install-user-skill.sh`, `scripts/validate-skill.*`, and concise marketplace docs over a complex plugin catalog.
- **License:** MIT
- **Confidence:** MEDIUM
- **Source:** GitHub repo — https://github.com/secondsky/claude-skills
- **Checked:** 2026-05-05

### ITEM-prior-art-8: `803/skills-supply`

- **URL:** https://github.com/803/skills-supply
- **What it does well:** Provides a CLI (`sk`) for declaring, fetching, and syncing `SKILL.md` packages from `agents.toml` into agent directories. It distinguishes project scope from global scope, supports Claude Code’s `~/.claude/skills/`, tracks installed files with `.sk-state.json`, and can extract skills from `.claude-plugin/plugin.json` packages.
- **What it lacks:** It is an external package manager, not a convention every Claude Code user will already have. Adding it as a required install dependency would raise the setup burden for a simple single-skill repo.
- **What we can learn:** Implement local install behavior with package-manager discipline: idempotent copy/sync, clear target path, dry-run or validation option if feasible, and avoid overwriting unmanaged user files without warning. Do not require `skills-supply` for this repo; mention it only as an optional advanced route if users already use it.
- **License:** MIT
- **Confidence:** MEDIUM
- **Source:** GitHub repo — https://github.com/803/skills-supply
- **Checked:** 2026-05-05

### ITEM-prior-art-9: `sickn33/antigravity-awesome-skills`

- **URL:** https://github.com/sickn33/antigravity-awesome-skills
- **What it does well:** Demonstrates mature public distribution for a very large multi-agent skill catalog: npm/npx installer, filtering by category/risk/tags, docs, catalogs, web UI, `.claude-plugin`, plugin folders, tests, validation, security scans, releases, `CONTRIBUTING.md`, `CODE_OF_CONDUCT.md`, `SECURITY.md`, and separate code/content licensing.
- **What it lacks:** The scale and aggregation model create quality, attribution, and maintenance complexity that does not fit a focused single-skill package. License metadata is mixed and more complex than needed.
- **What we can learn:** Only borrow the public-readiness pattern, not the catalog complexity: include security policy, code of conduct, contribution guide, license, validation/test commands, and clear release notes. Avoid introducing npm/npx distribution unless there is a concrete Node-based installer or multi-agent catalog requirement.
- **License:** Code/tooling MIT; content CC BY 4.0 per fetched README summary.
- **Confidence:** MEDIUM
- **Source:** GitHub repo — https://github.com/sickn33/antigravity-awesome-skills
- **Checked:** 2026-05-05

### ITEM-prior-art-10: GitHub public repository community health documentation

- **URL:** https://docs.github.com/en/communities/setting-up-your-project-for-healthy-contributions/about-community-profiles-for-public-repositories
- **What it does well:** Defines GitHub’s public-repo community checklist: `README`, `LICENSE`, `CONTRIBUTING`, `CODE_OF_CONDUCT`, security policy, and issue templates/forms. Related GitHub docs recommend README content covering what the project does, why it is useful, usage, getting started, help/support, maintainers/contributors, and links to contribution/license/conduct docs. Issue templates belong in `.github/ISSUE_TEMPLATE`; PR templates can live at root, `docs`, or `.github`.
- **What it lacks:** It is generic repository guidance and does not understand Claude Code skills, approval-gated agent behavior, or SEO/AEO evidence rules.
- **What we can learn:** Build the public repo around GitHub’s checklist plus domain-specific warnings. Add `README.md`, `LICENSE`, `CONTRIBUTING.md`, `CODE_OF_CONDUCT.md`, `SECURITY.md`, `.github/ISSUE_TEMPLATE/*`, `.github/pull_request_template.md`, and `SUPPORT.md` or support instructions. The README should document install, validation, threat model/permissions, evidence requirements, test commands, and how to report unsafe SEO/AEO output.
- **License:** N/A
- **Confidence:** HIGH
- **Source:** Official docs — https://docs.github.com/en/communities/setting-up-your-project-for-healthy-contributions/about-community-profiles-for-public-repositories; https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/about-readmes; https://docs.github.com/en/communities/using-templates-to-encourage-useful-issues-and-pull-requests/about-issue-and-pull-request-templates
- **Checked:** 2026-05-05

### ITEM-prior-art-11: GitHub Actions `setup-python` and `setup-node`

- **URL:** https://github.com/actions/setup-python and https://github.com/actions/setup-node
- **What it does well:** Provides current official CI building blocks for mixed Python/Node repos. `actions/setup-python@v6` supports explicit Python versions and pip/pipenv/poetry caching. `actions/setup-node@v6` supports explicit Node versions and npm/yarn/pnpm package-data caching. Both examples use least-privilege workflow permissions such as `contents: read`. GitHub’s Python guide recommends explicit Python setup, dependency installation, and running project test commands such as `pytest`.
- **What it lacks:** The official Python guide result still showed `setup-python@v5` while the action README shows `@v6`; use the action README for the current major version. These docs do not prescribe skill-specific validation.
- **What we can learn:** Add a single CI workflow that runs on push/PR with `permissions: contents: read`, checks out code, sets up Python and Node only if both are actually used, installs locked dependencies (`pip` requirements/`pyproject` and `npm ci` when a lockfile exists), runs skill validation, CSV-profiler tests, markdown/link lint where feasible, and install-script smoke tests. Do not grant write permissions to CI by default.
- **License:** MIT for GitHub Actions repos; N/A for docs.
- **Confidence:** HIGH
- **Source:** Official action repos / GitHub docs — https://github.com/actions/setup-python; https://github.com/actions/setup-node; https://docs.github.com/actions/guides/building-and-testing-python; https://docs.github.com/en/actions/security-for-github-actions/security-guides/automatic-token-authentication
- **Checked:** 2026-05-05

### ITEM-prior-art-12: Meta Llama `prompt-ops`

- **URL:** https://github.com/meta-llama/prompt-ops
- **What it does well:** Shows public readiness for a prompt/tool package rather than a Claude-specific skill. It includes `.github`, `docs`, configs, `src/`, `tests`, `.coveragerc`, `.pre-commit-config.yaml`, `pyproject.toml`, `setup.py`, `MANIFEST.in`, `LICENSE`, `CODE_OF_CONDUCT.md`, and `CONTRIBUTING.md`. README covers purpose, requirements, workflow, install, API keys, data formats, providers, examples, and deeper guides.
- **What it lacks:** It is a Python package for prompt optimization, not a Claude Code skill repo. Its API-key/provider surface would be overkill and potentially dangerous if copied into an approval-gated SEO/AEO skill without care.
- **What we can learn:** Treat helper scripts like real software: test them, document inputs/outputs, include fixtures, define local commands, and keep secrets/API keys out of the repo. For CSV-profiler hardening, add tests and fixtures that exercise malformed GA4/GSC CSVs, schema variation, and failure reporting without inventing metrics.
- **License:** MIT
- **Confidence:** MEDIUM
- **Source:** GitHub repo — https://github.com/meta-llama/prompt-ops
- **Checked:** 2026-05-05

## Confidence Summary

| Item ID | Level | Source Type | URL/Reference |
|---------|-------|-------------|---------------|
| ITEM-prior-art-1 | HIGH | Official docs | https://code.claude.com/docs/en/skills |
| ITEM-prior-art-2 | HIGH | Official docs | https://code.claude.com/docs/en/plugins; https://code.claude.com/docs/en/plugin-marketplaces |
| ITEM-prior-art-3 | HIGH | GitHub repo / Official example | https://github.com/anthropics/skills |
| ITEM-prior-art-4 | HIGH | Official standard site | https://agentskills.io |
| ITEM-prior-art-5 | MEDIUM | GitHub repo | https://github.com/posit-dev/skills |
| ITEM-prior-art-6 | MEDIUM | GitHub repo | https://github.com/huggingface/skills |
| ITEM-prior-art-7 | MEDIUM | GitHub repo | https://github.com/secondsky/claude-skills |
| ITEM-prior-art-8 | MEDIUM | GitHub repo | https://github.com/803/skills-supply |
| ITEM-prior-art-9 | MEDIUM | GitHub repo | https://github.com/sickn33/antigravity-awesome-skills |
| ITEM-prior-art-10 | HIGH | Official docs | https://docs.github.com/en/communities/setting-up-your-project-for-healthy-contributions/about-community-profiles-for-public-repositories |
| ITEM-prior-art-11 | HIGH | Official action repos / GitHub docs | https://github.com/actions/setup-python; https://github.com/actions/setup-node |
| ITEM-prior-art-12 | MEDIUM | GitHub repo | https://github.com/meta-llama/prompt-ops |
