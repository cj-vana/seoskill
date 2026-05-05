**1. EXISTING SOLUTIONS**

Open-source: Google Lighthouse, axe-core, Playwright, SiteOne Crawler, Scrapy, BeautifulSoup, remark/markdownlint, Vale, CSVKit, DuckDB, and Pandas cover pieces of SEO/AEO auditing, crawling, content linting, and GA4/GSC CSV analysis. They are useful building blocks, but none package the full “analysis-first, evidence-gated SEO/AEO assistant skill” workflow.

Commercial: Screaming Frog, Sitebulb, Ahrefs, Semrush, Moz, SE Ranking, Botify, BrightEdge, seoClarity, Conductor, Clearscope, MarketMuse, SurferSEO, ContentKing, GA4, and Google Search Console dominate this space. Most are dashboard-first, API-first, or crawler-first. The gap for this project is a portable Claude Code skill that works locally on repo/content data, avoids invented metrics, and treats external tools as approval-gated evidence sources.

Recommendation: position this as a local expert workflow layer, not a replacement for Ahrefs/Semrush/Screaming Frog. Its value should be repeatable analysis, CSV profiling, content recommendations, repository-aware documentation, and safe handoff instructions.

**2. RECOMMENDED STACK**

Use a boring, scriptable stack:

- Runtime: Python `3.12`
- Test runner: `pytest==8.3.x`
- Lint/format: `ruff==0.9.x`
- Type checking: `mypy==1.14.x` if Python scripts grow beyond small utilities
- CSV/data profiling: Python stdlib `csv`, `statistics`, `datetime`; add `pandas==2.2.x` only if the profiler needs real dataframe operations
- CLI scripts: `argparse` or `typer==0.15.x`; prefer `argparse` unless command UX becomes complex
- Shell validation: `shellcheck` for install scripts
- Markdown: `markdownlint-cli2`, `prettier==3.4.x`, `lychee` for links if CI can tolerate network-disabled/local-only modes
- CI: GitHub Actions with macOS and Ubuntu jobs, minimum checks for install dry-run, tests, lint, markdown validation, and package integrity

Avoid: heavyweight crawlers, browser automation, Google API clients, or paid SEO SDKs in the core install path. Avoid npm-based CLIs unless the repo already needs Node. Avoid any dependency that makes skill installation feel like installing an SEO platform.

**3. ARCHITECTURE**

Structure the repo around clear boundaries:

- `.claude/skills/seo-aeo/`: canonical skill source, including `SKILL.md`, scripts, examples, and fixtures
- `scripts/`: installation, validation, packaging, and smoke-test commands
- `tests/`: fixture-driven tests for CSV profiling, install behavior, path handling, and no-network assumptions
- `docs/`: usage, troubleshooting, release process, maintainer notes
- `.github/`: CI, issue templates, PR template, security policy, funding/community files if relevant

Data flow should be explicit:

1. User invokes skill.
2. Skill gathers local evidence first.
3. External tools require approval.
4. CSV inputs are profiled before analysis.
5. Recommendations cite observed evidence.
6. Content output is blocked unless evidence exists.
7. Install scripts copy the skill into the user-level Claude skills directory and verify presence without mutating unrelated user config.

Keep the skill itself declarative and readable. Put fragile logic in tested scripts, not buried in prose. Treat the installed user-level skill as a build artifact copied from the repo source.

**4. PITFALLS**

The biggest risk is turning the project into an overbuilt SEO product. Keep the core narrow: installable skill, validation, fixtures, docs, and safe analysis workflow.

Common mistakes to prevent:

- Invented SEO/AEO metrics: require source labels for every metric and distinguish observed data from interpretation.
- Unsafe CSV handling: detect encodings, delimiters, missing headers, huge files, bad dates, duplicate columns, and mixed numeric formats.
- Hidden network behavior: CI and install scripts should pass without network access unless explicitly running release/link checks.
- Fragile macOS assumptions: support quoted paths, spaces in usernames, existing skill directories, and idempotent reinstall.
- Repo-readiness theater: docs must match actual commands. Every README command should be runnable.
- Skill drift: add a validation test that the packaged/installable skill matches the source directory.
- Over-permissive install scripts: never delete broad directories; backup or overwrite only the exact target skill path.

**5. QUESTIONS**

- What exact user-level Claude skills path should be treated as canonical on this machine?
- Should install overwrite an existing `seo-aeo` skill automatically, back it up, or fail unless `--force` is passed?
- What CSV profiler fixes are already uncommitted, and which behaviors must be locked with regression fixtures?
- Is the public repo meant to distribute only the skill, or also example SEO/AEO workflows and sample datasets?
- Should CI be fully offline, or can it include optional network checks for links/releases?
- What license is intended: permissive MIT/Apache-2.0, or something more restrictive?
- Should the repository include Claude-specific language only, or keep the workflow portable enough for other coding agents later?
19,967
