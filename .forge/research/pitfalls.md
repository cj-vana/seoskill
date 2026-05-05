# Pitfalls Research: User-Level Claude Code Skill Packaging and Public Repository Readiness

Project focus: package the existing `.claude/skills/seo-aeo/` skill for user-level installation on macOS and make the workspace safe and useful as a public GitHub repository, while preserving approval-gated behavior and the current GA4/GSC CSV profiler hardening fixes.

### ITEM-pitfalls-1: Installing to the wrong Claude Code skill scope or shadowing another skill

- **What goes wrong:** The installer copies files to a project skill path (`.claude/skills/seo-aeo`) instead of the personal path (`~/.claude/skills/seo-aeo`), omits `SKILL.md`, changes the directory name, or unintentionally shadows a project skill with the same name because personal skills override project skills.
- **Root cause:** Claude Code skill discovery is path- and name-sensitive: user-level skills live at `~/.claude/skills/<skill-name>/SKILL.md`, project skills live at `.claude/skills/<skill-name>/SKILL.md`, and scope precedence affects which skill is used.
- **Prevention:** Make the installer copy exactly `.claude/skills/seo-aeo/` to `~/.claude/skills/seo-aeo/`; validate the destination contains `SKILL.md`; print a post-install verification command; warn before overwriting an existing `~/.claude/skills/seo-aeo`; avoid changing the skill name during packaging.
- **Severity:** CRITICAL
- **Phase relevance:** Install script and package validation phase
- **Confidence:** HIGH
- **Source:** Official docs — https://code.claude.com/docs/en/skills
- **Checked:** 2026-05-05

### ITEM-pitfalls-2: Shipping broad `allowed-tools` or dynamic shell execution in a public skill

- **What goes wrong:** A public `SKILL.md` grants broad tool pre-approval, or uses dynamic shell injection such as ``!`command` ``, so users who trust the repository can trigger commands without noticing the full side effects. This is especially risky for SEO workflows that may run crawlers, `npx`, repo edits, or external services.
- **Root cause:** Claude Code `allowed-tools` pre-approves matching tools while a skill is active; it does not restrict all other tools. Dynamic context injection executes shell commands before Claude sees the rendered skill content. Project skills also participate in workspace trust decisions.
- **Prevention:** Keep `seo-aeo/SKILL.md` free of `allowed-tools` unless a future command needs a narrowly scoped allowlist; do not add dynamic shell injection to public skill instructions; keep helper script execution approval-gated in the skill body; document that users should review `SKILL.md` before installation. Current codebase check found no `allowed-tools` or dynamic shell injection in `.claude/skills/seo-aeo/SKILL.md`.
- **Severity:** CRITICAL
- **Phase relevance:** Skill metadata review and public security review phase
- **Confidence:** HIGH
- **Source:** Official docs + codebase — https://code.claude.com/docs/en/skills; `/Users/cjvana/Documents/GitHub/seoskill/.claude/skills/seo-aeo/SKILL.md`
- **Checked:** 2026-05-05

### ITEM-pitfalls-3: Auto-invoking side-effectful workflows instead of preserving analysis-first behavior

- **What goes wrong:** The packaged skill starts editing repositories, running crawls, installing tools, creating issues/PRs, or publishing content because the description is too broad or the instructions imply implementation by default.
- **Root cause:** Claude can automatically load skills based on the `description` unless `disable-model-invocation: true` is set. Once loaded, skill content stays in context across turns, so ambiguous side-effect guidance can persist through a session.
- **Prevention:** Preserve the existing analysis-first contract in `SKILL.md`; keep side-effect rules explicit; do not add installer, publishing, or deployment behaviors to the SEO/AEO skill; if future install/release skills are added, mark them `disable-model-invocation: true`. Current `SKILL.md` correctly says edits and external tools require user approval.
- **Severity:** CRITICAL
- **Phase relevance:** Skill behavior preservation and README usage guidance phase
- **Confidence:** HIGH
- **Source:** Official docs + codebase — https://code.claude.com/docs/en/skills; `/Users/cjvana/Documents/GitHub/seoskill/.claude/skills/seo-aeo/SKILL.md:67-77`
- **Checked:** 2026-05-05

### ITEM-pitfalls-4: Publishing real GSC, GA4, crawler, keyword, or customer SEO data

- **What goes wrong:** Public fixtures, examples, `.seo-aeo/runs/` artifacts, CSV profiler output, screenshots, or issue templates expose raw queries, landing pages, referrers, revenue, customer notes, competitors, private URLs, staging domains, or commercial analytics patterns.
- **Root cause:** SEO/AEO workflows intentionally ingest sensitive business data. The existing profiler includes `sample_rows` by default, which is useful locally but can copy raw cell values into generated JSON/Markdown. Google Analytics customers control report/export access and must not send PII to GA; Search Console query/page reports expose search terms and URLs that can be commercially sensitive even when aggregated.
- **Prevention:** Use only synthetic fixtures in the public repo; gitignore `.seo-aeo/runs/`, raw exports, screenshots, and local reports; document `--max-sample-rows 0` for shareable profiler output; add issue/PR template warnings not to paste private analytics; require a manual review before committing any generated artifacts.
- **Severity:** CRITICAL
- **Phase relevance:** Fixtures, docs, `.gitignore`, issue templates, and release checklist phase
- **Confidence:** HIGH
- **Source:** Official docs + codebase — https://support.google.com/analytics/answer/6004245; https://support.google.com/webmasters/answer/7576553; `/Users/cjvana/Documents/GitHub/seoskill/.claude/skills/seo-aeo/scripts/profile_csv.py:171-257`
- **Checked:** 2026-05-05

### ITEM-pitfalls-5: Relying on GitHub push protection after secrets or private files are already in history

- **What goes wrong:** The repository is made public after API keys, customer exports, local paths, generated reports, or private notes were committed. Even if files are deleted later, old commits, forks, clones, PR refs, and cached views can preserve the data.
- **Root cause:** Git history is durable and distributed. GitHub push protection helps block detected secrets before they enter a repository, but it can be bypassed and does not detect every sensitive business artifact. Removing sensitive data requires rotation, history rewriting, force-push coordination, and sometimes GitHub Support.
- **Prevention:** Before public release, run local secret/content scans across the full working tree and history; inspect untracked files; remove `.forge.bak.*`, `__pycache__`, raw exports, and generated local artifacts from the publish set; rotate any exposed credentials before history cleanup; enable secret scanning and push protection after repo creation.
- **Severity:** CRITICAL
- **Phase relevance:** Pre-publication repository audit and GitHub setup phase
- **Confidence:** HIGH
- **Source:** Official docs — https://docs.github.com/en/code-security/concepts/secret-security/about-push-protection; https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/removing-sensitive-data-from-a-repository
- **Checked:** 2026-05-05

### ITEM-pitfalls-6: Publishing Forge working state, backups, caches, or local orchestration artifacts

- **What goes wrong:** Public users see `.forge/` plans/reviews, `.forge.bak.*`, local base refs, temporary research, deleted review artifacts, Python `__pycache__`, or machine-specific paths. These files can confuse contributors and may leak implementation process, local context, or stale guidance.
- **Root cause:** Brownfield packaging often starts from an active workspace rather than a clean public repository. The current working tree contains `.forge.bak.1778009124/`, deleted `.forge/` planning artifacts, and `tests/__pycache__/` as untracked or modified local state.
- **Prevention:** Treat publication as an allowlist, not a bulk push: include the skill, tests, installer, CI, and public docs; exclude Forge orchestration state, backups, caches, raw run artifacts, and machine-local files via `.gitignore` and explicit staging. Keep `.forge/research/pitfalls.md` for synthesis only, not as public product documentation unless intentionally curated.
- **Severity:** MODERATE
- **Phase relevance:** Repo cleanup, `.gitignore`, and staging phase
- **Confidence:** HIGH
- **Source:** Codebase inspection — `git status --short` in `/Users/cjvana/Documents/GitHub/seoskill`
- **Checked:** 2026-05-05

### ITEM-pitfalls-7: Insecure GitHub Actions workflows for public pull requests

- **What goes wrong:** A contributor opens a fork PR that changes tests or scripts, and CI runs it with write permissions, secrets, self-hosted runner access, or `pull_request_target` checkout. The workflow can exfiltrate secrets, tamper with releases, or abuse repository permissions.
- **Root cause:** Public PR code is untrusted. GitHub explicitly warns against combining privileged events such as `pull_request_target` or `workflow_run` with checkout/execution of untrusted code. Over-permissive `GITHUB_TOKEN` and inline shell interpolation also widen the blast radius.
- **Prevention:** Use `pull_request` for CI; set top-level `permissions: contents: read`; do not expose secrets to PR tests; avoid self-hosted runners for public PRs; do not use `pull_request_target` unless no untrusted code is checked out or executed; pin third-party actions to commit SHAs or at minimum controlled major versions; quote untrusted values passed to shell.
- **Severity:** CRITICAL
- **Phase relevance:** CI workflow design phase
- **Confidence:** HIGH
- **Source:** Official docs — https://docs.github.com/enterprise-cloud@latest/actions/security-guides/security-hardening-for-github-actions
- **Checked:** 2026-05-05

### ITEM-pitfalls-8: Flaky or non-reproducible CI for a mixed Python/Node skill package

- **What goes wrong:** CI passes locally but fails publicly because Python/Node versions drift, cache keys restore stale dependencies, `node_modules` is cached incorrectly, or tests rely on a local environment. Contributors lose confidence in the package and maintainers disable checks.
- **Root cause:** The skill has both Python helpers and Node helpers, but a public repo needs deterministic CI declarations. GitHub setup actions cache package-manager data, not `node_modules`; broad cache keys can restore unintended caches; newer setup actions have runner version requirements.
- **Prevention:** Pin explicit Python and Node versions in CI; run the exact local commands already validated (`python3 -m pytest tests/test_profile_csv.py tests/test_repo_inventory.py` and `node --test tests/test_external_tools.mjs`); use `actions/setup-python@v6` and `actions/setup-node@v6` with lockfile-aware caches only if dependency files exist; keep cache paths narrow; avoid large matrices until the package has real compatibility needs. Existing tests passed locally on 2026-05-05.
- **Severity:** MODERATE
- **Phase relevance:** CI and test-command documentation phase
- **Confidence:** HIGH
- **Source:** Official docs + codebase test run — https://docs.github.com/en/actions/reference/workflows-and-actions/dependency-caching; https://github.com/actions/setup-node; https://github.com/actions/setup-python
- **Checked:** 2026-05-05

### ITEM-pitfalls-9: Publishing install scripts that overwrite user data or encourage unsafe `curl | bash`

- **What goes wrong:** The installer overwrites an existing user skill, follows unsafe symlinks, mishandles paths with spaces, mutates Claude settings, downloads code from a moving branch, or is documented primarily as `curl ... | bash` with no review step.
- **Root cause:** Install scripts run in a user’s home directory and touch configuration that affects all Claude Code projects. Shell install snippets are easy to copy but hard for users to inspect, verify, or roll back.
- **Prevention:** Provide a local, reviewable installer checked into the repo; require `--force` to overwrite; create timestamped backups; quote every path; use `mktemp` for staging; never edit `~/.claude/settings.json`; support `--dry-run` and `--uninstall`; document manual copy as the safest path; if remote install is later added, publish versioned release artifacts and checksums instead of branch-tip `curl | bash`.
- **Severity:** CRITICAL
- **Phase relevance:** Packaging/install scripts phase
- **Confidence:** MEDIUM
- **Source:** Ecosystem security guidance — https://gitlab.com/gitlab-org/gitlab-runner/-/merge_requests/6036; https://docs.github.com/actions/security-guides/security-hardening-for-github-actions
- **Checked:** 2026-05-05

### ITEM-pitfalls-10: Ambiguous or missing license blocks actual open-source reuse

- **What goes wrong:** The repository is public but has no license, or mixes incompatible licensing language across scripts, docs, and templates. Users can view and fork the repo on GitHub but do not have clear permission to reuse, modify, redistribute, or package the skill.
- **Root cause:** GitHub public visibility is not the same as open-source licensing. Without a license, default copyright applies. Public repo templates and default community files do not supply a license automatically.
- **Prevention:** Add a root `LICENSE` before public release; use a permissive license such as MIT unless the maintainer explicitly wants patent language (Apache-2.0) or copyleft; mention the license in README; avoid separate conflicting licenses for docs/templates unless there is a clear reason.
- **Severity:** MODERATE
- **Phase relevance:** Public repository documentation phase
- **Confidence:** HIGH
- **Source:** Official docs — https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/licensing-a-repository
- **Checked:** 2026-05-05

### ITEM-pitfalls-11: Community files that invite public disclosure of vulnerabilities or private SEO data

- **What goes wrong:** Issue templates ask users to attach real GA4/GSC exports, paste private URLs, disclose security bugs publicly, or open vague support requests with no reproducible test case. Maintainers then have to redact public issues or close untriageable reports.
- **Root cause:** GitHub community health files are often copied generically. For an SEO/AEO skill, the support boundary must explicitly distinguish synthetic test fixtures, private analytics data, and vulnerability reports.
- **Prevention:** Add repository-level `SECURITY.md`, `CONTRIBUTING.md`, `SUPPORT.md`, issue templates, and a PR template; route vulnerabilities to private disclosure; warn users not to include raw analytics/customer data; require reproduction with synthetic fixtures or redacted profiles; add PR checklist items for tests, docs, no raw exports, and no broad skill permissions.
- **Severity:** MODERATE
- **Phase relevance:** Community docs and templates phase
- **Confidence:** HIGH
- **Source:** Official docs — https://docs.github.com/en/communities/setting-up-your-project-for-healthy-contributions/creating-a-default-community-health-file
- **Checked:** 2026-05-05

### ITEM-pitfalls-12: Letting optional SEO tools run in CI, examples, or installation without approval

- **What goes wrong:** Public CI or example commands run Lighthouse, Unlighthouse, link checkers, crawlers, or `npx` against live websites; installs mutate target dependency files; tests unintentionally hit network-visible URLs; users believe planned commands have already run.
- **Root cause:** SEO tooling frequently requires live URLs, external commands, dependency downloads, and crawl scope decisions. The existing skill intentionally treats these as approval-gated, but packaging can accidentally turn examples into executable CI or installer behavior.
- **Prevention:** CI should unit-test the planner behavior only, not execute live tools; keep `external_tools.mjs run` requiring `--execute`; document that live crawls require explicit user approval; never add external crawls to install scripts or default examples; record tool command/version/date only when a user-approved run actually occurs.
- **Severity:** CRITICAL
- **Phase relevance:** CI, examples, and README command documentation phase
- **Confidence:** HIGH
- **Source:** Codebase + official Actions security guidance — `/Users/cjvana/Documents/GitHub/seoskill/.claude/skills/seo-aeo/reference/external-tools.md`; `/Users/cjvana/Documents/GitHub/seoskill/.claude/skills/seo-aeo/scripts/external_tools.mjs`; https://docs.github.com/enterprise-cloud@latest/actions/security-guides/security-hardening-for-github-actions
- **Checked:** 2026-05-05

### ITEM-pitfalls-13: Losing the uncommitted GA4/GSC CSV profiler hardening fixes during cleanup

- **What goes wrong:** Public-readiness cleanup resets or omits the current uncommitted `profile_csv.py` and `tests/test_profile_csv.py` changes, reintroducing brittle export detection, missing GA4 revenue/key-event handling, or weak GSC dimension-export support.
- **Root cause:** The workspace is brownfield and not clean. Repository cleanup for publishing can mistakenly discard unstaged modifications while removing local Forge artifacts and caches.
- **Prevention:** Treat `.claude/skills/seo-aeo/scripts/profile_csv.py` and `tests/test_profile_csv.py` as intentional changes; stage them explicitly when committing; run the existing tests after cleanup; avoid destructive git commands. Local validation on 2026-05-05 passed 12 Python tests and 6 Node tests.
- **Severity:** CRITICAL
- **Phase relevance:** Cleanup, staging, and validation phase
- **Confidence:** HIGH
- **Source:** Codebase inspection and local tests — `/Users/cjvana/Documents/GitHub/seoskill/.claude/skills/seo-aeo/scripts/profile_csv.py`; `/Users/cjvana/Documents/GitHub/seoskill/tests/test_profile_csv.py`
- **Checked:** 2026-05-05

## Confidence Summary

| Item ID | Level | Source Type | URL/Reference |
|---------|-------|-------------|---------------|
| ITEM-pitfalls-1 | HIGH | Official docs | https://code.claude.com/docs/en/skills |
| ITEM-pitfalls-2 | HIGH | Official docs + Codebase | https://code.claude.com/docs/en/skills; `/Users/cjvana/Documents/GitHub/seoskill/.claude/skills/seo-aeo/SKILL.md` |
| ITEM-pitfalls-3 | HIGH | Official docs + Codebase | https://code.claude.com/docs/en/skills; `/Users/cjvana/Documents/GitHub/seoskill/.claude/skills/seo-aeo/SKILL.md:67-77` |
| ITEM-pitfalls-4 | HIGH | Official docs + Codebase | https://support.google.com/analytics/answer/6004245; https://support.google.com/webmasters/answer/7576553; `/Users/cjvana/Documents/GitHub/seoskill/.claude/skills/seo-aeo/scripts/profile_csv.py:171-257` |
| ITEM-pitfalls-5 | HIGH | Official docs | https://docs.github.com/en/code-security/concepts/secret-security/about-push-protection; https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/removing-sensitive-data-from-a-repository |
| ITEM-pitfalls-6 | HIGH | Codebase inspection | `git status --short` in `/Users/cjvana/Documents/GitHub/seoskill` |
| ITEM-pitfalls-7 | HIGH | Official docs | https://docs.github.com/enterprise-cloud@latest/actions/security-guides/security-hardening-for-github-actions |
| ITEM-pitfalls-8 | HIGH | Official docs + Codebase test run | https://docs.github.com/en/actions/reference/workflows-and-actions/dependency-caching; https://github.com/actions/setup-node; https://github.com/actions/setup-python |
| ITEM-pitfalls-9 | MEDIUM | Ecosystem security guidance | https://gitlab.com/gitlab-org/gitlab-runner/-/merge_requests/6036; https://docs.github.com/actions/security-guides/security-hardening-for-github-actions |
| ITEM-pitfalls-10 | HIGH | Official docs | https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/licensing-a-repository |
| ITEM-pitfalls-11 | HIGH | Official docs | https://docs.github.com/en/communities/setting-up-your-project-for-healthy-contributions/creating-a-default-community-health-file |
| ITEM-pitfalls-12 | HIGH | Codebase + Official docs | `/Users/cjvana/Documents/GitHub/seoskill/.claude/skills/seo-aeo/reference/external-tools.md`; https://docs.github.com/enterprise-cloud@latest/actions/security-guides/security-hardening-for-github-actions |
| ITEM-pitfalls-13 | HIGH | Codebase inspection and local tests | `/Users/cjvana/Documents/GitHub/seoskill/.claude/skills/seo-aeo/scripts/profile_csv.py`; `/Users/cjvana/Documents/GitHub/seoskill/tests/test_profile_csv.py` |
