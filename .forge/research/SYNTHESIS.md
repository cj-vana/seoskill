# Research Synthesis

## Status
- Files synthesized: stack.md, pitfalls.md, architecture.md, prior-art.md, codex-analysis.md, PROJECT.md
- Files missing: none
- Overall confidence: HIGH

## Executive Summary

This is a brownfield packaging and public-readiness project for an already implemented Claude Code skill, not a new SEO platform. The proven path is to keep `.claude/skills/seo-aeo/` as the canonical source, install that directory unchanged into the user-level Claude skills path, and add a thin, auditable repository layer around it: install/update/uninstall scripts, validation, tests, CI, docs, and community files. The skill should remain markdown-first and evidence-gated, with helper scripts treated as bundled utilities rather than a Python or npm product.

The recommended technical approach is a low-dependency stack: shell scripts for local installation, Python standard-library tests plus Node's built-in test runner for existing helper scripts, optional Ruff/ShellCheck/Markdown linting for public quality, and GitHub Actions with least-privilege read-only permissions. Public repository readiness should be structural, not cosmetic: README and docs must match runnable commands; CI must prove the package installs and validates; `.gitignore` and tests must prevent generated SEO/AEO artifacts, Forge state, raw analytics exports, caches, and private data from entering the public package.

Top risks are safety regression, private SEO/analytics data disclosure, unsafe installer behavior, insecure public CI, and losing the current uncommitted CSV-profiler hardening fixes. Mitigate by preserving no broad `allowed-tools`, no dynamic shell injection, analysis-first behavior, explicit approval gates for external tools and repo edits, synthetic fixtures only, local secret/artifact review before publication, idempotent installer behavior with dry-run and `--force`, and explicit tests for CSV profiler behavior. Prior art supports this: official Claude docs define the skill layout and user path, public skill repos show install/docs/marketplace patterns, and GitHub community-health guidance provides the public repo checklist.

## Key Decisions (resolved by research)

1. Keep `.claude/skills/seo-aeo/` as the canonical skill source; do not move it into `src/`, PyPI, npm, or a duplicated plugin tree. Source refs: ITEM-stack-1, ITEM-architecture-1, ITEM-prior-art-1.
2. Install as a user-level skill by copying/syncing `.claude/skills/seo-aeo/` to `~/.claude/skills/seo-aeo/`. Source refs: ITEM-stack-1, ITEM-stack-7, ITEM-architecture-2, ITEM-pitfalls-1.
3. Preserve the skill's safety posture: no broad `allowed-tools`, no dynamic shell injection, no automatic crawls, no automatic repo edits, and no content output without evidence. Source refs: ITEM-pitfalls-2, ITEM-pitfalls-3, ITEM-pitfalls-12, ITEM-architecture-11.
4. Use a reviewable local shell installer, not `curl | bash`, Homebrew, npm global installs, or Python package entry points for v1. Source refs: ITEM-stack-7, ITEM-pitfalls-9, ITEM-prior-art-8.
5. Use standard-library Python `unittest` and Node `node:test` as baseline validation; avoid pytest/Jest/Vitest unless the test surface grows. Source refs: ITEM-stack-3, ITEM-stack-4, ITEM-pitfalls-8.
6. Add a single validation command/script as the contract for local development, CI, and release readiness. Source refs: ITEM-architecture-4, ITEM-prior-art-6, ITEM-prior-art-12.
7. Public CI should run on `push` and `pull_request`, use read-only `contents: read`, avoid secrets and self-hosted runners, and not run live SEO tools. Source refs: ITEM-stack-8, ITEM-stack-9, ITEM-architecture-5, ITEM-pitfalls-7, ITEM-pitfalls-12.
8. Public fixtures must be synthetic only; generated `.seo-aeo` runs, raw GA4/GSC exports, crawler output, screenshots, caches, and Forge/backups should be excluded. Source refs: ITEM-architecture-6, ITEM-pitfalls-4, ITEM-pitfalls-5, ITEM-pitfalls-6.
9. Add public repository docs and community files at root and under `.github/`; keep runtime skill guidance inside the skill directory and contributor guidance outside it. Source refs: ITEM-stack-10, ITEM-architecture-7, ITEM-architecture-8, ITEM-prior-art-10.
10. Include and protect the current uncommitted CSV-profiler hardening fixes in the implementation plan and test suite. Source refs: ITEM-pitfalls-13, PROJECT.md constraints.
11. Do not create a GitHub repo, push commits/tags, publish releases, or perform other network-visible actions without explicit maintainer confirmation. Source refs: ITEM-architecture-9, ITEM-stack-12, PROJECT.md constraints.
12. Treat Claude Code plugin/marketplace support as optional distribution infrastructure; do not duplicate the skill for v1 unless the user explicitly wants marketplace distribution now. Source refs: ITEM-stack-2, ITEM-architecture-3, ITEM-architecture-10, ITEM-prior-art-2.

## Questions for User

### Q-1: Should the canonical user-level install target be `~/.claude/skills/seo-aeo`, or should the installer support a custom `CLAUDE_SKILLS_DIR` target as first-class behavior?

- **Category:** constraints
- **Why it matters:** This determines installer defaults, validation output, docs, and how the actual local installation on this machine should be performed.
- **Default recommendation:** Use `~/.claude/skills/seo-aeo` as the default, with `CLAUDE_SKILLS_DIR` supported for tests and advanced users.
- **Source refs:** ITEM-stack-1, ITEM-stack-7, ITEM-architecture-2, ITEM-pitfalls-1, ITEM-prior-art-1
- **Priority:** HIGH

### Q-2: If an existing user-level `seo-aeo` skill is already installed, should install fail, back it up, or overwrite it with `--force`?

- **Category:** risk
- **Why it matters:** Overwrite behavior is the highest-impact installer safety decision and affects idempotency, rollback, and user trust.
- **Default recommendation:** Fail by default, support `--force` with a timestamped backup of exactly the existing `seo-aeo` target, and provide `--dry-run`.
- **Source refs:** ITEM-stack-7, ITEM-architecture-2, ITEM-pitfalls-1, ITEM-pitfalls-9, ITEM-prior-art-8
- **Priority:** HIGH

### Q-3: Should this Forge run perform the actual user-level installation on this machine after scripts validate, or stop at a dry-run plus instructions?

- **Category:** constraints
- **Why it matters:** The project goal includes installing the skill locally, but the plan needs a clear gate before mutating `~/.claude/skills` if an existing install is present.
- **Default recommendation:** Run validation and installer dry-run first; perform the real install only after confirming target state and backup/overwrite behavior.
- **Source refs:** ITEM-stack-7, ITEM-architecture-2, ITEM-pitfalls-1, ITEM-pitfalls-9, PROJECT.md constraints
- **Priority:** HIGH

### Q-4: Should optional Claude Code plugin/marketplace metadata be added now, or deferred until after the public repository exists?

- **Category:** prior-art
- **Why it matters:** Plugin metadata can improve future public distribution but adds namespace/versioning decisions and validation complexity beyond direct user-level installation.
- **Default recommendation:** Defer marketplace distribution for v1; document it as a future path. If metadata is added now, do not duplicate the skill and prefer commit-SHA versioning initially.
- **Source refs:** ITEM-stack-2, ITEM-architecture-3, ITEM-architecture-10, ITEM-prior-art-2, ITEM-prior-art-3
- **Priority:** MEDIUM

### Q-5: Which license should the public repository use?

- **Category:** constraints
- **Why it matters:** Public visibility is not open-source permission; license choice must be settled before public sharing.
- **Default recommendation:** Use MIT for simplicity unless the maintainer wants Apache-2.0 patent language.
- **Source refs:** ITEM-pitfalls-10, ITEM-stack-10, ITEM-architecture-8, ITEM-prior-art-10
- **Priority:** HIGH

### Q-6: How much linting should CI require for v1: zero-dependency tests only, or tests plus Ruff, ShellCheck, and Markdown linting?

- **Category:** technical
- **Why it matters:** More checks improve public quality but add tool installation and potential contributor friction.
- **Default recommendation:** Baseline CI should run standard-library Python tests, Node tests, validation, and installer dry-run. Add Ruff and ShellCheck if they can be installed/pinned cleanly; make Markdown/link checks non-blocking or separate if they require network access.
- **Source refs:** ITEM-stack-4, ITEM-stack-5, ITEM-stack-8, ITEM-stack-11, ITEM-pitfalls-8
- **Priority:** MEDIUM

### Q-7: Should public CI be fully offline after checkout, or may it install linters/actions dependencies while still avoiding live SEO/network crawls?

- **Category:** technical
- **Why it matters:** This affects whether CI can use Ruff/markdownlint/ShellCheck and whether link checking is allowed.
- **Default recommendation:** Keep installer/tests/live skill behavior offline and no-network; allow GitHub Actions to fetch official setup actions and pinned lint dependencies, but do not run live crawlers or external SEO tools.
- **Source refs:** ITEM-stack-8, ITEM-stack-11, ITEM-pitfalls-7, ITEM-pitfalls-8, ITEM-pitfalls-12
- **Priority:** MEDIUM

### Q-8: What public examples should ship: only synthetic fixtures and invocation examples, or also sample datasets/workflow outputs?

- **Category:** scope
- **Why it matters:** Examples make the repo useful, but SEO/analytics samples can leak private data or encourage users to paste sensitive exports.
- **Default recommendation:** Ship synthetic fixtures and redacted/minimal examples only; do not include real GA4, GSC, crawler, keyword, or customer exports.
- **Source refs:** ITEM-architecture-6, ITEM-pitfalls-4, ITEM-pitfalls-11, ITEM-prior-art-12
- **Priority:** HIGH

### Q-9: Which CSV-profiler hardening behaviors must be locked with regression fixtures before public release?

- **Category:** technical
- **Why it matters:** The project explicitly requires preserving uncommitted GA4/GSC CSV-profiler fixes, and tests need to define the non-regression contract.
- **Default recommendation:** Add or preserve fixtures for GA4 revenue/key-event fields, GSC dimension exports, malformed headers, duplicate columns, dates, mixed numeric formats, and safe sample-row handling.
- **Source refs:** ITEM-pitfalls-4, ITEM-pitfalls-13, ITEM-prior-art-12, PROJECT.md constraints
- **Priority:** HIGH

### Q-10: Should shareable profiler output default to zero sample rows, or should the current sample-row behavior remain default with strong documentation warnings?

- **Category:** risk
- **Why it matters:** Sample rows improve local debugging but can expose raw queries, URLs, customer data, or revenue values in generated files.
- **Default recommendation:** Keep local profiler behavior useful, but document `--max-sample-rows 0` for shareable output and ensure examples/issues never request raw sample rows.
- **Source refs:** ITEM-pitfalls-4, ITEM-pitfalls-11, ITEM-architecture-6
- **Priority:** MEDIUM

### Q-11: Should release packaging create a deterministic zip artifact for the skill directory, or is script/manual install enough for v1?

- **Category:** technical
- **Why it matters:** A zip artifact improves inspectability and release hygiene but adds another packaging path to validate.
- **Default recommendation:** Add a package script that builds `dist/seo-aeo-skill.zip` from exactly `.claude/skills/seo-aeo/`, but do not publish a GitHub Release without approval.
- **Source refs:** ITEM-stack-12, ITEM-architecture-9, ITEM-prior-art-3
- **Priority:** MEDIUM

### Q-12: What repository name, owner/contact, security reporting path, and support channels should public docs use?

- **Category:** ux
- **Why it matters:** README, SECURITY, SUPPORT, issue templates, and optional plugin metadata need stable public-facing identifiers.
- **Default recommendation:** Use placeholders where unavoidable during local preparation; require final maintainer confirmation before push/publication.
- **Source refs:** ITEM-stack-10, ITEM-architecture-8, ITEM-architecture-9, ITEM-prior-art-10
- **Priority:** HIGH

### Q-13: Should the README position the skill as Claude Code-specific, or as Claude Code-first but Agent Skills-compatible where practical?

- **Category:** prior-art
- **Why it matters:** Positioning affects terminology, install instructions, and future compatibility with other coding agents.
- **Default recommendation:** Position it as Claude Code-first because the install target and safety model are Claude Code-specific, while noting it follows the Agent Skills folder convention where practical.
- **Source refs:** ITEM-prior-art-1, ITEM-prior-art-4, ITEM-stack-1
- **Priority:** LOW

### Q-14: Should issue templates allow users to attach generated profiles/reports, or require synthetic/redacted reproductions only?

- **Category:** risk
- **Why it matters:** Public issue intake can accidentally collect private analytics, URLs, query terms, vulnerabilities, or customer data.
- **Default recommendation:** Require synthetic or redacted reproductions; route security issues privately; warn users not to paste raw exports or generated run artifacts.
- **Source refs:** ITEM-pitfalls-4, ITEM-pitfalls-11, ITEM-stack-10, ITEM-architecture-8
- **Priority:** HIGH

### Q-15: Should public docs include explicit examples of approval-gated external tools, or keep external tool references minimal to avoid encouraging live crawls?

- **Category:** ux
- **Why it matters:** Users need to understand the skill's value and safety gates, but examples must not normalize unapproved live crawling or network calls.
- **Default recommendation:** Document external tools as optional, approval-gated evidence sources with dry command examples; never run them in CI or install scripts.
- **Source refs:** ITEM-pitfalls-2, ITEM-pitfalls-3, ITEM-pitfalls-12, ITEM-architecture-11
- **Priority:** MEDIUM

## Technical Direction

### Stack

- **Runtime/package model:** Standalone Claude Code skill directory at `.claude/skills/seo-aeo/`, installed by filesystem copy/sync to `~/.claude/skills/seo-aeo/`. Do not package as PyPI/npm for v1. Source refs: ITEM-stack-1, ITEM-architecture-1.
- **Installer:** macOS-friendly shell scripts under `scripts/`, preferably named clearly for user scope, e.g. `install-user-skill.sh`, `uninstall-user-skill.sh`, `validate-skill.sh`, and optionally `package-skill.sh` or `.py`. Scripts should support quoted paths, `--dry-run`, `--force`, exact-path backup, custom `CLAUDE_SKILLS_DIR`, and no network calls. Source refs: ITEM-stack-7, ITEM-pitfalls-9, ITEM-architecture-2.
- **Tests:** Use `python3 -m unittest discover -s tests -p 'test_*.py'` and `node --test tests/*.mjs` as the default zero-package test stack. Existing CSV profiler and external tool tests should remain central. Source refs: ITEM-stack-3, ITEM-stack-4, ITEM-pitfalls-13.
- **Lint/quality:** Add minimal `pyproject.toml` for Ruff configuration if Ruff is adopted; run `ruff check .` and `ruff format --check .`. Use `node --check` for JavaScript syntax. Add ShellCheck/Markdown linting only if the required tools are clearly documented and CI installation is acceptable. Source refs: ITEM-stack-5, ITEM-stack-6, ITEM-stack-11.
- **CI:** GitHub Actions on push/PR, least-privilege `permissions: contents: read`, official setup actions, explicit Python/Node versions, no secrets, no `pull_request_target`, no self-hosted runners, no live SEO tools. Source refs: ITEM-stack-8, ITEM-stack-9, ITEM-architecture-5, ITEM-pitfalls-7.
- **Docs:** Markdown-only public docs; no Docusaurus/MkDocs/VitePress for v1. Root README plus `docs/installation.md`, `docs/usage.md`, `docs/development.md`, security/privacy guidance, and community health files. Source refs: ITEM-stack-10, ITEM-stack-11, ITEM-architecture-7.
- **Packaging:** Optional deterministic zip containing exactly the `seo-aeo/` skill directory, not tests, `.git`, `.forge`, caches, or generated artifacts. Publishing remains approval-gated. Source refs: ITEM-stack-12, ITEM-architecture-9.

Supplemental Codex analysis agrees with the low-dependency approach: use Python standard library for CSV profiling unless real dataframe operations become necessary, avoid heavyweight crawlers/browser automation/paid SEO SDKs in the core path, and treat this as a local expert workflow layer rather than an SEO dashboard replacement.

### Architecture

The repository should be structured around clean boundaries:

- `.claude/skills/seo-aeo/`: canonical runtime skill source, including `SKILL.md`, `workflows/`, `reference/`, `templates/`, `examples/`, and helper `scripts/`. Source refs: ITEM-architecture-1.
- `scripts/`: install, uninstall, update/sync, validation, and optional packaging scripts. Source refs: ITEM-architecture-2, ITEM-stack-7.
- `tests/`: fixture-driven regression tests for CSV profiling, external tool planning behavior, repo inventory, install behavior, package boundaries, and no private/generated artifacts. Source refs: ITEM-architecture-4, ITEM-architecture-12.
- `docs/`: contributor/maintainer/user docs that should not become runtime skill context. Source refs: ITEM-architecture-7.
- `.github/`: CI, issue forms, PR template, and optional Dependabot for GitHub Actions. Source refs: ITEM-architecture-5, ITEM-architecture-8, ITEM-stack-9.
- Root files: `README.md`, `LICENSE`, `CONTRIBUTING.md`, `CODE_OF_CONDUCT.md`, `SECURITY.md`, `SUPPORT.md`, `CHANGELOG.md`, `.gitignore`, and `pyproject.toml` only if tool config is added. Source refs: ITEM-architecture-7, ITEM-architecture-8, ITEM-stack-10.

The package data flow should remain explicit: local evidence first; CSV profiling before analytics interpretation; external tools and repo edits only after approval; recommendations cite observed evidence; generated content remains blocked unless sufficient evidence exists; install scripts copy the source skill to the user-level destination and verify only that exact target.

### Prior Art to Leverage

- **Official Claude Code Skills docs:** Use the documented `SKILL.md` directory structure, user skill path, invocation model, supporting files, and `${CLAUDE_SKILL_DIR}` conventions. Source refs: ITEM-prior-art-1.
- **Official Claude plugin/marketplace docs:** Borrow validation and optional future distribution patterns, but keep direct user-level install primary. Source refs: ITEM-prior-art-2.
- **Anthropic `anthropics/skills`:** Use simple public README, skill examples, and optional marketplace metadata patterns; avoid license ambiguity. Source refs: ITEM-prior-art-3.
- **Agent Skills standard:** Keep `SKILL.md` portable and supporting files progressively disclosed; do not bloat `SKILL.md` with all docs. Source refs: ITEM-prior-art-4.
- **Posit/Hugging Face skill repos:** Offer multiple install paths only if they map to real validated directories; validate advertised metadata. Source refs: ITEM-prior-art-5, ITEM-prior-art-6.
- **skills-supply/package-manager discipline:** Borrow idempotent sync, explicit target, and tracked install discipline conceptually; do not require it as a dependency. Source refs: ITEM-prior-art-8.
- **GitHub community health docs:** Add standard public repository files and structured issue/PR templates tailored to SEO data privacy and skill behavior. Source refs: ITEM-prior-art-10.
- **GitHub setup actions:** Use official setup-python/setup-node and least-privilege CI. Source refs: ITEM-prior-art-11.

## Detailed Planning Implications

1. **Start with an inventory and preservation step.** Identify intentional changes, especially `.claude/skills/seo-aeo/scripts/profile_csv.py` and `tests/test_profile_csv.py`, and avoid destructive cleanup. Source refs: ITEM-pitfalls-13.
2. **Implement `.gitignore` and package boundary tests early.** Exclude `.seo-aeo/`, `.forge/` publication artifacts, `.forge.bak.*`, raw exports, screenshots, caches, temporary install backups, `dist/`, and local Claude settings. Then add/extend tests to assert forbidden artifacts are absent. Source refs: ITEM-architecture-6, ITEM-architecture-12, ITEM-pitfalls-4, ITEM-pitfalls-6.
3. **Build installer before docs.** The README/docs should describe commands that exist and pass. Installer contract should include source path verification, destination path, `SKILL.md` verification, dry-run, exact backup behavior, force behavior, and post-install check. Source refs: ITEM-architecture-2, ITEM-pitfalls-9.
4. **Create a single validation entrypoint.** `scripts/validate-skill.sh` should run structural checks, Python tests, Node tests, optional syntax/lint checks, package-boundary checks, and optional `claude plugin validate .` only when plugin metadata and the Claude CLI are available. Source refs: ITEM-architecture-4.
5. **Keep CI aligned to local validation.** CI should call the same validation command or the same underlying commands in the same order. It should also run install dry-run or install into a temporary `CLAUDE_SKILLS_DIR` to prove user-level installation logic without mutating the runner home. Source refs: ITEM-stack-8, ITEM-architecture-5.
6. **Preserve approval gates in both code and docs.** Add README/security text and PR checklist items that reject broad `allowed-tools`, dynamic shell injection, automatic external crawls, automatic repo edits, or invented SEO/AEO metrics. Source refs: ITEM-pitfalls-2, ITEM-pitfalls-3, ITEM-pitfalls-12, ITEM-architecture-11.
7. **Document public data hygiene prominently.** README, SECURITY, SUPPORT, CONTRIBUTING, issue templates, and PR template should warn against raw GA4/GSC/crawler/keyword/customer data and require synthetic or redacted reproduction. Source refs: ITEM-pitfalls-4, ITEM-pitfalls-11.
8. **Add docs in layers.** README quickstart first, then `docs/installation.md`, `docs/usage.md`, `docs/development.md`, and security/privacy docs. Avoid putting contributor workflow details inside `.claude/skills/seo-aeo/` unless the skill should use them at runtime. Source refs: ITEM-architecture-7.
9. **Use public readiness as an allowlist.** When preparing commits, stage only skill source, tests, scripts, docs, CI, and community files; do not bulk-add local orchestration state. Source refs: ITEM-pitfalls-5, ITEM-pitfalls-6.
10. **Gate network-visible actions.** The plan may prepare repo metadata, release notes, and package artifacts, but must ask before creating a GitHub repo, pushing, tagging, enabling GitHub features, or publishing releases. Source refs: ITEM-architecture-9, PROJECT.md constraints.
11. **If plugin support is included, validate without duplication.** Add metadata only if requested, keep the skill as the single source, avoid explicit version fields until a release process exists, and validate paths. Source refs: ITEM-architecture-3, ITEM-architecture-10, ITEM-prior-art-2.
12. **Lock CSV-profiler fixes with fixtures.** Ensure tests cover the hardening behaviors from fictional-project testing and that public fixtures are synthetic. Source refs: ITEM-pitfalls-13, ITEM-prior-art-12.

## Risk Register

| Priority | Risk | Severity | Mitigation | Source refs |
|----------|------|----------|------------|-------------|
| 1 | Installing to wrong scope, missing `SKILL.md`, or shadowing another skill | CRITICAL | Copy exactly `.claude/skills/seo-aeo/` to `~/.claude/skills/seo-aeo/`; validate destination; warn about precedence; provide dry-run and post-install checks. | ITEM-pitfalls-1, ITEM-stack-1, ITEM-architecture-2 |
| 2 | Broad tool preapproval, dynamic shell injection, or safety-gate regression | CRITICAL | Keep no broad `allowed-tools`; avoid dynamic shell context; document approval gates; add review/test checks for skill metadata. | ITEM-pitfalls-2, ITEM-pitfalls-3, ITEM-architecture-11 |
| 3 | Publishing private GA4/GSC/crawler/customer SEO data | CRITICAL | Synthetic fixtures only; gitignore generated artifacts/raw exports; issue/PR warnings; document zero sample rows for shareable profiles; manual pre-public review. | ITEM-pitfalls-4, ITEM-pitfalls-11, ITEM-architecture-6 |
| 4 | Sensitive data or local artifacts already in history before public release | CRITICAL | Run pre-public working tree/history scan; stage by allowlist; enable GitHub secret scanning/push protection after repo creation; do not rely on deletion after publish. | ITEM-pitfalls-5, ITEM-pitfalls-6 |
| 5 | Unsafe public CI for fork PRs | CRITICAL | Use `pull_request`, read-only token, no secrets, no self-hosted runners, no `pull_request_target` with untrusted checkout, quote shell inputs. | ITEM-pitfalls-7, ITEM-stack-9, ITEM-architecture-5 |
| 6 | Install scripts overwrite user data or normalize unsafe remote execution | CRITICAL | Local reviewable installer; fail by default; `--force` with exact backup; `--dry-run`; no mutation of Claude settings; no `curl | bash`. | ITEM-pitfalls-9, ITEM-stack-7 |
| 7 | Optional SEO tools run without approval in CI/examples/install | CRITICAL | Tests should validate planner behavior only; external tool execution requires explicit `--execute`/approval; never run live crawls by default. | ITEM-pitfalls-12, ITEM-architecture-11 |
| 8 | Losing uncommitted CSV-profiler hardening fixes | CRITICAL | Treat profiler/test changes as intentional; stage explicitly; add regression fixtures; run validation after cleanup; avoid destructive git commands. | ITEM-pitfalls-13 |
| 9 | Flaky mixed Python/Node CI | MODERATE | Use explicit Python/Node versions; run exact local commands; avoid broad caches and large matrices until needed. | ITEM-pitfalls-8, ITEM-stack-4, ITEM-stack-8 |
| 10 | Missing or ambiguous license blocks reuse | MODERATE | Add root `LICENSE`, reference it in README, avoid conflicting doc/template licenses. | ITEM-pitfalls-10, ITEM-prior-art-10 |
| 11 | Community files invite disclosure of vulnerabilities/private data | MODERATE | Add SECURITY/SUPPORT/CONTRIBUTING and structured issue forms that require redaction or synthetic fixtures and route vulnerabilities privately. | ITEM-pitfalls-11, ITEM-stack-10 |
| 12 | Repo-readiness theater: docs describe commands that do not work | MODERATE | Implement scripts/validation first; make README commands runnable; CI should exercise documented commands. | ITEM-architecture-4, codex-analysis |

## Conflicts & Tradeoffs

1. **Standalone-only v1 vs plugin/marketplace readiness.** Stack research recommends standalone user-level installer for this Forge run and deferring plugin duplication (ITEM-stack-2). Architecture research says plugin metadata can be added without duplication if marketplace distribution is desired (ITEM-architecture-3, ITEM-architecture-10). Resolution: primary deliverable should be standalone install; ask whether optional plugin metadata belongs in v1.
2. **Zero-dependency validation vs public polish linting.** Stack research recommends standard-library `unittest` and `node:test` for baseline validation (ITEM-stack-4), while also recommending Ruff, ShellCheck, and possible Markdown linting for quality (ITEM-stack-5, ITEM-stack-11). Resolution: tests/validation are mandatory; linting can be added if pinned and documented without making install heavy.
3. **CI no hidden network behavior vs CI tool installation.** Pitfalls research warns against hidden network behavior and live SEO tools in CI/install/examples (ITEM-pitfalls-12), while stack/prior-art recommend GitHub Actions setup actions and optional linters (ITEM-stack-8, ITEM-prior-art-11). Resolution: prohibit live SEO/network crawls and installer network calls; allow CI dependency setup only for documented validation tools.
4. **Helpful profiler sample rows vs privacy-safe shareable output.** Pitfalls research notes profiler `sample_rows` are useful locally but can leak private values (ITEM-pitfalls-4). Resolution: keep local utility but document `--max-sample-rows 0` and prohibit raw sample rows in public issues/examples.
5. **Current GitHub Actions major versions differ across research.** Architecture mentions `actions/setup-python@v5` and `setup-node@v4` (ITEM-architecture-5), while stack/prior-art identify current `@v6` majors (ITEM-stack-8, ITEM-prior-art-11). Resolution: use current supported official major versions at implementation time, with Dependabot for GitHub Actions updates.
6. **As complete as possible vs no network-visible actions.** Project scope asks for comprehensive public readiness, but constraints require confirmation before GitHub repo creation, push, or releases. Resolution: prepare all local files, docs, CI config, and release checklist; stop before network-visible actions and ask.

## Confidence Assessment

| Dimension | Status | Confidence | Notes |
|-----------|--------|------------|-------|
| stack | complete | HIGH | Clear recommendation for standalone skill layout, shell installer, low-dependency tests, GitHub Actions, docs/community files, and optional zip packaging. Some lint/tooling choices remain user preference. |
| pitfalls | complete | HIGH | Strong risk coverage for installer safety, skill permissions, private data, CI security, generated artifacts, licensing, community intake, external tools, and CSV-profiler fixes. |
| architecture | complete | HIGH | Clear repository boundaries, install layer, validation contract, CI structure, docs/community layout, release gates, optional plugin metadata, and package-boundary tests. |
| prior-art | complete | HIGH | Official Claude/GitHub docs and multiple public skill repos support the recommended approach; marketplace/plugin guidance is useful but optional. |
| codex-analysis | complete | MEDIUM | Supplemental only. Broadly agrees with low-dependency local expert workflow positioning, but lacks ITEM IDs and is not used as a review. |
