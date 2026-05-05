# Stack Research: Public Packaging for `seo-aeo` Claude Code Skill

Project: package an existing Claude Code skill under `.claude/skills/seo-aeo/`, install it as a user-level skill on macOS, include current CSV-profiler hardening fixes, and prepare the repository for public GitHub-style use without changing the skill's safety posture.

Checked: 2026-05-05

### ITEM-stack-1: Keep standalone Claude Code skill layout as the canonical source

- **Recommendation:** Keep `.claude/skills/seo-aeo/` as the canonical skill source and install it by copying that directory to `~/.claude/skills/seo-aeo/`. Validate that `SKILL.md` has frontmatter, a concise description, supporting files under `workflows/`, `reference/`, `templates/`, `examples/`, and helper scripts under `scripts/`.
- **Rationale:** Claude Code skills are directory-based packages with `SKILL.md` as the required entrypoint. Official docs define personal skills at `~/.claude/skills/<skill-name>/SKILL.md` and project skills at `.claude/skills/<skill-name>/SKILL.md`; the current repository already matches the project-skill convention. The public repo should therefore make installation a deterministic filesystem copy rather than inventing a package registry or runtime service.
- **Confidence:** HIGH
- **Source:** Official docs — https://code.claude.com/docs/en/skills
- **Checked:** 2026-05-05
- **Alternatives rejected:** Do not move the skill into an application framework or package it as an npm/PyPI runtime dependency. That adds install friction and does not match Claude Code's native skill discovery model.

### ITEM-stack-2: Use plugin packaging only if marketplace distribution becomes a goal

- **Recommendation:** For this Forge run, ship a standalone user-level installer and document optional future plugin conversion. Do not duplicate the skill into a plugin tree unless the user wants `/seo-aeo:...` namespaced plugin installation or marketplace distribution.
- **Rationale:** Claude Code docs distinguish standalone `.claude/` configuration for personal/project skills from plugins for versioned community/team distribution via marketplaces. Plugins are excellent for marketplace updates and conflict-free namespacing, but they require `.claude-plugin/plugin.json`, a root `skills/` tree, and different invocation names. The project's explicit install target is user-level `~/.claude/skills/`, so standalone is the simpler, lower-risk v1 package.
- **Confidence:** HIGH
- **Source:** Official docs — https://code.claude.com/docs/en/plugins; https://code.claude.com/docs/en/plugin-marketplaces
- **Checked:** 2026-05-05
- **Alternatives rejected:** Do not maintain two hand-edited copies of the skill (`.claude/skills/seo-aeo` and `skills/seo-aeo`) because drift would break public trust. If plugin distribution is later chosen, generate or relocate the layout deliberately.

### ITEM-stack-3: Require only Python 3.10+ and Node.js 20+ for maintainers

- **Recommendation:** Document Python 3.10+ and Node.js 20+ as maintainer/test requirements; keep the runtime scripts compatible with newer Python 3.13/3.14 and Node 22/24. Keep end-user skill usage markdown-first so users only need Python/Node when running bundled helper scripts or repository tests.
- **Rationale:** The current helper scripts are Python standard-library scripts plus one ESM Node helper. Python 3.13 and 3.14 are supported bugfix branches in 2026, but requiring the newest Python would reduce portability. Node's built-in `node:test` is stable since Node 20, which is enough for the existing MJS tests without adding Jest/Vitest.
- **Confidence:** MEDIUM
- **Source:** Official docs/search + codebase — https://devguide.python.org/versions/; https://nodejs.org/api/test.html; `/Users/cjvana/Documents/GitHub/seoskill/tests/test_external_tools.mjs`
- **Checked:** 2026-05-05
- **Alternatives rejected:** Do not require pandas, DuckDB, Playwright, Jest, or a Node package install for baseline validation. The skill should remain usable in locked-down website repositories and easy to audit.

### ITEM-stack-4: Use standard-library test runners as the default test stack

- **Recommendation:** Add repository scripts/commands that run `python3 -m unittest discover -s tests -p 'test_*.py'` for Python helpers and `node --test tests/*.mjs` for Node helpers. Keep pytest as a future upgrade only if fixtures/parametrization become materially more complex.
- **Rationale:** The existing tests already use `unittest` and `node:test`, so the public repo can run meaningful validation with zero package installation. Node's test runner is stable and exits non-zero on failures; Python's unittest is bundled. This matches the goal of public maintainability with minimal supply-chain surface.
- **Confidence:** HIGH
- **Source:** Official docs + codebase — https://nodejs.org/api/test.html; `/Users/cjvana/Documents/GitHub/seoskill/tests/test_profile_csv.py`; `/Users/cjvana/Documents/GitHub/seoskill/tests/test_repo_inventory.py`; `/Users/cjvana/Documents/GitHub/seoskill/tests/test_external_tools.mjs`
- **Checked:** 2026-05-05
- **Alternatives rejected:** Do not introduce pytest, tox, Jest, or Vitest for v1. They are good tools, but here they mainly add dependency management rather than coverage.

### ITEM-stack-5: Add Ruff and syntax checks, not a broad formatter/toolchain

- **Recommendation:** Add Ruff for Python lint/format checking via `ruff check .` and `ruff format --check .`, plus `python3 -m py_compile` or test execution for syntax coverage. For JavaScript, use `node --check .claude/skills/seo-aeo/scripts/external_tools.mjs` and `node --test`; avoid ESLint unless JS surface area grows.
- **Rationale:** Ruff is current, fast, configurable in `pyproject.toml`, and its official CI commands are non-mutating when run with `--check`. The repository has small Python scripts and one Node script, so Ruff plus built-in Node checks gives enough quality signal without creating package-lock churn.
- **Confidence:** HIGH
- **Source:** Official docs — https://docs.astral.sh/ruff/configuration/; https://nodejs.org/api/test.html
- **Checked:** 2026-05-05
- **Alternatives rejected:** Do not add Black+Flake8+isort stacks or ESLint/Prettier for a tiny helper-script repo. Use one Python tool and built-in Node validation first.

### ITEM-stack-6: Use `pyproject.toml` for tool configuration, not Python distribution packaging

- **Recommendation:** Add a minimal `pyproject.toml` for `[tool.ruff]` configuration and, if pytest is later adopted, pytest config. Do not add a build backend or publishable `[project]` package unless the helper scripts are converted into an installable Python CLI.
- **Rationale:** Modern Python tooling supports `pyproject.toml` for tool config, but this repository's actual deliverable is a Claude Code skill directory, not a Python package. Avoiding wheel metadata prevents users from confusing the install path (`~/.claude/skills/seo-aeo`) with a Python package install.
- **Confidence:** MEDIUM
- **Source:** Official docs — https://packaging.python.org/en/latest/guides/writing-pyproject-toml/; https://docs.pytest.org/en/stable/reference/customize.html; https://docs.astral.sh/ruff/configuration/
- **Checked:** 2026-05-05
- **Alternatives rejected:** Do not publish to PyPI or require `pip install .` for skill installation. That would install Python metadata while leaving Claude Code's skill discovery untouched.

### ITEM-stack-7: Add macOS-friendly shell install, uninstall, and validation scripts

- **Recommendation:** Add `scripts/install-user-skill.sh`, `scripts/uninstall-user-skill.sh`, and `scripts/validate-skill.sh` using Bash or POSIX shell. The installer should copy `.claude/skills/seo-aeo/` to `${CLAUDE_SKILLS_DIR:-$HOME/.claude/skills}/seo-aeo`, create parents, refuse to overwrite by default, support `--force` and `--dry-run`, and avoid network calls.
- **Rationale:** The install target is local user-level Claude Code skills on macOS. A transparent shell script is easiest for users to inspect, works without package managers, and aligns with Claude Code's documented filesystem locations. Validation should check `SKILL.md`, required subdirectories, script executability/importability, and that no generated `.seo-aeo` artifacts or private exports are included.
- **Confidence:** HIGH
- **Source:** Official docs + project constraints — https://code.claude.com/docs/en/skills; project prompt install target
- **Checked:** 2026-05-05
- **Alternatives rejected:** Do not use curl-pipe-shell, Homebrew, npm global installs, or Python entry points for v1. They add network visibility, platform assumptions, or unrelated package infrastructure.

### ITEM-stack-8: Use GitHub Actions with Python and Node matrices plus install validation

- **Recommendation:** Add `.github/workflows/ci.yml` that runs on pull requests and pushes: checkout, setup Python, setup Node, run Ruff checks, Python unittest, Node test, skill validation, and a dry-run/local temp install test. Use `permissions: contents: read` by default and avoid secrets.
- **Rationale:** GitHub Actions official docs recommend checkout, `setup-python`, explicit Python versions, dependency caching when dependencies exist, and running normal project test commands. `actions/setup-python@v6` and `actions/setup-node@v6` are current major releases from the official action repos. This repo has no package dependencies, so CI can be fast and deterministic while proving the public install path works.
- **Confidence:** HIGH
- **Source:** Official docs — https://docs.github.com/actions/guides/building-and-testing-python; https://github.com/actions/setup-python; https://github.com/actions/setup-node
- **Checked:** 2026-05-05
- **Alternatives rejected:** Do not add deployment jobs, release publishing, or workflows that call external SEO tools by default. Those create network-visible side effects and do not validate the skill package itself.

### ITEM-stack-9: Add security automation appropriate for a public repo

- **Recommendation:** Add Dependabot for `github-actions` updates and consider an OpenSSF Scorecard workflow after the repo is public. Keep workflow token permissions read-only unless a job explicitly needs more, treat PR inputs as untrusted, and avoid secrets in CI.
- **Rationale:** GitHub's Actions security guidance emphasizes least-privilege `GITHUB_TOKEN`, careful third-party action use, safe PR handling, and script-injection precautions. Dependabot supports `package-ecosystem: github-actions` with weekly schedules. Scorecard gives public repositories automated security-health checks, but it is most useful once the repository exists on GitHub.
- **Confidence:** HIGH
- **Source:** Official docs — https://docs.github.com/en/actions/reference/security/secure-use; https://docs.github.com/en/code-security/dependabot/dependabot-version-updates/configuring-dependabot-version-updates; https://scorecard.dev/
- **Checked:** 2026-05-05
- **Alternatives rejected:** Do not require secret-bearing workflows, publishing tokens, or self-hosted runners. Do not run Scorecard locally as a substitute for repo hygiene; use it as an ongoing public-repo signal.

### ITEM-stack-10: Use GitHub community health files and issue forms

- **Recommendation:** Add `README.md`, `CONTRIBUTING.md`, `SECURITY.md`, `CODE_OF_CONDUCT.md`, `LICENSE`, `.github/ISSUE_TEMPLATE/*.yml`, `.github/ISSUE_TEMPLATE/config.yml`, and `.github/PULL_REQUEST_TEMPLATE.md`. Use structured issue forms for bug reports, skill behavior reports, and feature requests.
- **Rationale:** GitHub recognizes issue templates/forms under `.github/ISSUE_TEMPLATE`, PR templates under `.github`/root/docs, and security policies via `SECURITY.md`. For a public AI-assistant skill, structured templates should ask for Claude Code version, install method, OS, command/mode, expected vs actual behavior, and whether logs/exports contain private analytics data.
- **Confidence:** HIGH
- **Source:** Official docs — https://docs.github.com/en/communities/using-templates-to-encourage-useful-issues-and-pull-requests/about-issue-and-pull-request-templates; https://docs.github.com/en/code-security/getting-started/adding-a-security-policy-to-your-repository
- **Checked:** 2026-05-05
- **Alternatives rejected:** Do not rely on a bare README alone. Public contributors need clear safety boundaries, vulnerability reporting, and reproducible bug intake.

### ITEM-stack-11: Keep docs Markdown-only; add lightweight markdown/shell linting if scripts are added

- **Recommendation:** Use plain Markdown docs in the repository instead of a docs site generator. Optionally add markdownlint-cli2 for `.md` files and ShellCheck for installer scripts in CI once those files exist.
- **Rationale:** The deliverable is consumed directly in GitHub and Claude Code, so a static docs site adds maintenance without improving installation. Markdown linting and ShellCheck catch public-repo polish issues and shell installer mistakes while staying lightweight.
- **Confidence:** MEDIUM
- **Source:** Official/project docs — https://github.com/DavidAnson/markdownlint-cli2; https://github.com/koalaman/shellcheck; project deliverable constraints
- **Checked:** 2026-05-05
- **Alternatives rejected:** Do not add Docusaurus, MkDocs, or VitePress for v1. A docs site would create Node/Python dependency trees unrelated to skill quality.

### ITEM-stack-12: Package release artifacts as deterministic zip archives, not published packages

- **Recommendation:** Add a `scripts/package-skill.py` or `scripts/package-skill.sh` that creates `dist/seo-aeo-skill.zip` containing exactly the `seo-aeo/` skill directory and excludes tests, `.git`, `.forge`, caches, and generated artifacts. CI can upload this as an artifact; publishing a GitHub Release should remain approval-gated.
- **Rationale:** Claude Code skill installation is directory-based, and zip files are easy for public users to inspect and unpack into `~/.claude/skills/`. A deterministic archive also validates that the repo does not accidentally ship private test artifacts or Forge scratch files.
- **Confidence:** HIGH
- **Source:** Official docs + project constraints — https://code.claude.com/docs/en/skills; project prompt approval requirement for releases
- **Checked:** 2026-05-05
- **Alternatives rejected:** Do not publish npm/PyPI packages or auto-create releases during CI. Network-visible publishing must be explicitly confirmed, and package registries are not needed for Claude Code discovery.

## Confidence Summary

| Item ID | Level | Source Type | URL/Reference |
|---------|-------|-------------|---------------|
| ITEM-stack-1 | HIGH | Official docs | https://code.claude.com/docs/en/skills |
| ITEM-stack-2 | HIGH | Official docs | https://code.claude.com/docs/en/plugins; https://code.claude.com/docs/en/plugin-marketplaces |
| ITEM-stack-3 | MEDIUM | Official docs/search + codebase | https://devguide.python.org/versions/; https://nodejs.org/api/test.html; `/Users/cjvana/Documents/GitHub/seoskill/tests/test_external_tools.mjs` |
| ITEM-stack-4 | HIGH | Official docs + codebase | https://nodejs.org/api/test.html; `/Users/cjvana/Documents/GitHub/seoskill/tests/test_profile_csv.py`; `/Users/cjvana/Documents/GitHub/seoskill/tests/test_repo_inventory.py`; `/Users/cjvana/Documents/GitHub/seoskill/tests/test_external_tools.mjs` |
| ITEM-stack-5 | HIGH | Official docs | https://docs.astral.sh/ruff/configuration/; https://nodejs.org/api/test.html |
| ITEM-stack-6 | MEDIUM | Official docs | https://packaging.python.org/en/latest/guides/writing-pyproject-toml/; https://docs.pytest.org/en/stable/reference/customize.html; https://docs.astral.sh/ruff/configuration/ |
| ITEM-stack-7 | HIGH | Official docs + project constraints | https://code.claude.com/docs/en/skills; prompt project install target |
| ITEM-stack-8 | HIGH | Official docs | https://docs.github.com/actions/guides/building-and-testing-python; https://github.com/actions/setup-python; https://github.com/actions/setup-node |
| ITEM-stack-9 | HIGH | Official docs | https://docs.github.com/en/actions/reference/security/secure-use; https://docs.github.com/en/code-security/dependabot/dependabot-version-updates/configuring-dependabot-version-updates; https://scorecard.dev/ |
| ITEM-stack-10 | HIGH | Official docs | https://docs.github.com/en/communities/using-templates-to-encourage-useful-issues-and-pull-requests/about-issue-and-pull-request-templates; https://docs.github.com/en/code-security/getting-started/adding-a-security-policy-to-your-repository |
| ITEM-stack-11 | MEDIUM | Official/project docs | https://github.com/DavidAnson/markdownlint-cli2; https://github.com/koalaman/shellcheck; project prompt constraints |
| ITEM-stack-12 | HIGH | Official docs + project constraints | https://code.claude.com/docs/en/skills; prompt release approval constraint |
