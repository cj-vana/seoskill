# Stack Research: Claude Code SEO/AEO Skill

Project: reusable Claude Code skill for repo-centered SEO/AEO strategy, technical SEO audits, CSV-assisted analysis, content briefs, schema/indexing/Core Web Vitals guidance.

Checked: 2026-05-05

### ITEM-stack-1: Package as a Claude Code project skill with a concise `SKILL.md` entrypoint

- **Recommendation:** Build the deliverable as `.claude/skills/seo-aeo-strategist/SKILL.md` plus one-level supporting files (`workflows/`, `templates/`, `reference/`, `scripts/`). Keep `SKILL.md` as the routing layer and under 500 lines; install later by copying the skill directory to `~/.claude/skills/seo-aeo-strategist/` or by using it as a project skill in target repos.
- **Rationale:** Claude Code skills are filesystem artifacts with `SKILL.md` as the required entrypoint. Official Claude Code docs state skills can live at personal (`~/.claude/skills/<skill-name>/SKILL.md`) or project (`.claude/skills/<skill-name>/SKILL.md`) scope, and supporting files are optional. Anthropic best practices emphasize progressive disclosure: only metadata is preloaded, `SKILL.md` loads when relevant, and reference files/scripts are accessed on demand. This is exactly the right packaging model for a reusable SEO strategist workflow that must stay lightweight but still contain detailed audit rubrics and brief templates.
- **Confidence:** HIGH
- **Source:** Official docs — https://code.claude.com/docs/en/skills; https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices
- **Checked:** 2026-05-05
- **Alternatives rejected:** Do not build a standalone CLI/SaaS or a single huge prompt file. A standalone product adds deployment/auth/storage concerns the user explicitly does not need; a monolithic `SKILL.md` wastes context and makes Claude less likely to navigate task-specific guidance correctly.

### ITEM-stack-2: Use markdown-first workflows and templates as the core stack, not a framework

- **Recommendation:** Treat the “tech stack” as a documentation-driven skill: `SKILL.md` routes to focused markdown files such as `workflows/seo-audit.md`, `workflows/aeo-opportunity-analysis.md`, `workflows/technical-seo.md`, `workflows/content-brief.md`, `templates/audit-report.md`, `templates/content-brief.md`, and `reference/data-sources.md`. Use scripts only for deterministic file/CSV profiling, not for strategic reasoning.
- **Rationale:** Skill authoring guidance says Claude is already capable and skill content should add the missing procedure, constraints, templates, and domain conventions. SEO/AEO strategy requires judgment across codebase context, Search Console data, crawl exports, SERP/AEO opportunities, and business goals; trying to encode that as a rigid app/framework would reduce adaptability. Markdown workflows give Claude enough structure while preserving flexibility for unknown eventools.io data formats.
- **Confidence:** HIGH
- **Source:** Official docs — https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices
- **Checked:** 2026-05-05
- **Alternatives rejected:** Do not introduce React/Next.js, a database-backed dashboard, or a generic content generator. Those would shift the project away from a Claude Code skill and toward a product surface the user did not request.

### ITEM-stack-3: Add one small Python 3 stdlib CSV profiler/normalizer script

- **Recommendation:** Include a single `scripts/profile_csv.py` written for Python 3.10+ using only the standard library (`csv`, `json`, `argparse`, `pathlib`, `statistics`, `collections`). The script should inspect one or more CSV/TSV files, detect dialect heuristically, normalize headers, report row counts/sample columns/null-like values, identify likely export type (GSC, Screaming Frog, generic keyword/backlink/crawl export), and output JSON/Markdown summaries for Claude to consume.
- **Rationale:** CSV parsing is deterministic and error-prone enough to warrant a script, but not complex enough to justify pandas/DuckDB as default dependencies. Python’s `csv.DictReader` maps rows by headers, `Sniffer` can guess dialects, `newline=''` is required for correct handling of quoted embedded newlines, `field_size_limit()` handles very long SEO fields, and `restkey`/`restval` support ragged rows. A profiler lets Claude avoid guessing column meanings from raw files and keeps potentially large exports out of model context.
- **Confidence:** HIGH
- **Source:** Official docs — https://docs.python.org/3/library/csv.html
- **Checked:** 2026-05-05
- **Alternatives rejected:** Do not require pandas/openpyxl/duckdb by default. They are useful for heavy analysis, but they add installation friction and version-management overhead. Do not ask Claude to manually parse large CSVs in context; that is slow, lossy, and increases the chance of hallucinated column semantics.

### ITEM-stack-4: Make CSV support schema-flexible for Search Console and Screaming Frog exports

- **Recommendation:** Design CSV ingestion around loose column detection and data-source notes rather than fixed schemas. Support at minimum: Google Search Console performance exports (`queries`, `pages`, `countries`, `devices`, `search appearance`, `dates` style tabs/CSVs) and Screaming Frog SEO Spider exports (Internal, External, Response Codes, Page Titles, Meta Description, H1/H2, Images, Directives, Canonicals, Structured Data, Inlinks/Outlinks bulk exports). The script should preserve unknown columns and emit warnings instead of failing when columns differ.
- **Rationale:** Google confirms Search Console report exports are based on the current view, include chart/table data, and CSV exports may be capped/truncated (notably 1,000 row examples for many report exports), so aggregating rows can mislead. Screaming Frog exports many tabs, filters, and bulk datasets to CSV/Excel/Sheets; columns differ by tab and configuration. A flexible profiler is safer than hard-coded importers.
- **Confidence:** HIGH
- **Source:** Official docs — https://support.google.com/webmasters/answer/12919797; https://developers.google.com/search/blog/2020/02/data-export; https://www.screamingfrog.co.uk/seo-spider/user-guide/general/; https://www.screamingfrog.co.uk/seo-spider/user-guide/tabs/
- **Checked:** 2026-05-05
- **Alternatives rejected:** Do not promise complete Search Console analysis from manual CSV exports alone; exports can be representative/truncated. Do not assume a single Screaming Frog column set; crawl mode, filters, custom extraction, rendering, and export type change columns.

### ITEM-stack-5: Use repo-local inspection through Claude Code tools; avoid bundling a crawler initially

- **Recommendation:** Rely on Claude Code’s existing repo tools (`Read`, `Grep`, `Glob`/shell equivalents, and limited `Bash` commands when approved) to inspect frameworks, routes, metadata, sitemap/robots files, schema, redirects/config, content files, and build scripts. The skill should instruct Claude to first identify the project stack and only run repo-local commands that already exist (`npm run build`, `npm run lint`, framework-specific route inspection) when useful and safe.
- **Rationale:** The target workflow happens inside website repositories such as eventools.io. Claude Code already provides filesystem and shell access; bundling a custom crawler duplicates functionality and risks network side effects. A repo-centered skill should prioritize static inspection of source, configuration, generated metadata patterns, and existing project scripts before live crawling.
- **Confidence:** HIGH
- **Source:** Official docs — https://code.claude.com/docs/en/skills
- **Checked:** 2026-05-05
- **Alternatives rejected:** Do not ship a Node/Playwright crawler as a default dependency. Browser automation is powerful but heavier, may require browser installation, and is unnecessary for the first useful version of a repo-centered SEO skill.

### ITEM-stack-6: Keep Lighthouse/PageSpeed as optional external evidence, not bundled runtime

- **Recommendation:** Include workflow guidance for optional Lighthouse/PageSpeed/Core Web Vitals analysis, but do not bundle Lighthouse as a dependency. If the target repo already has Lighthouse, Playwright, WebPageTest, CrUX/PageSpeed data, or CI performance reports, instruct Claude to read those outputs. If not, ask before installing or running Lighthouse; document that Lighthouse CLI requires Node and Chrome in local workflows.
- **Rationale:** Core Web Vitals guidance is part of the requested skill, but running audits is environment-sensitive and can be slow/flaky. Official Lighthouse materials cover CLI/Node/PageSpeed usage, and current npm docs indicate the CLI requires Node 18.20+ and Google Chrome. Making Lighthouse optional keeps the skill lightweight while still allowing evidence-based performance recommendations when data exists.
- **Confidence:** MEDIUM
- **Source:** Official docs/search — https://developer.chrome.com/docs/lighthouse/overview/; https://www.npmjs.com/package/lighthouse; https://github.com/GoogleChrome/lighthouse
- **Checked:** 2026-05-05
- **Alternatives rejected:** Do not add `lighthouse` to a package manifest or require Chrome/Node as part of skill installation. Do not infer real Core Web Vitals from static code alone; use static findings as hypotheses and ask for CrUX/GSC/PageSpeed/Lighthouse evidence when decisions depend on field or lab performance.

### ITEM-stack-7: Avoid `allowed-tools` broad grants in the first version

- **Recommendation:** Omit `allowed-tools` initially, or use only narrow read/profile commands if later proven necessary. The skill should ask Claude to request approval before running scripts or shell commands, especially in third-party website repos.
- **Rationale:** Claude Code supports `allowed-tools` in skill frontmatter, but docs clarify it pre-approves tools while the skill is active and does not restrict other tools. Project skills with broad tool grants require trust review because a skill can grant itself broad access. An SEO skill will inspect unknown repos and potentially untrusted CSVs, so conservative permissions are the safer default.
- **Confidence:** HIGH
- **Source:** Official docs — https://code.claude.com/docs/en/skills
- **Checked:** 2026-05-05
- **Alternatives rejected:** Do not include broad grants such as `allowed-tools: Bash(*)` or automatic shell injection commands. They increase risk without materially improving the strategist workflow.

### ITEM-stack-8: Use no persistent database; write generated artifacts as local Markdown/JSON/CSV files

- **Recommendation:** Store outputs as repo-local artifacts only when the user asks, using paths such as `seo-audit.md`, `seo-opportunities.csv`, `content-briefs/<slug>.md`, or `.seo-skill/analysis.json` in the target repo. The skill repository itself should not include a database or service.
- **Rationale:** The deliverable is a reusable Claude Code skill, not an application. SEO analysis artifacts are naturally document-based and should be reviewable in git. JSON summaries from scripts are enough for intermediate machine-readable state; Markdown and CSV are enough for human deliverables and stakeholder handoff.
- **Confidence:** HIGH
- **Source:** Official docs — https://code.claude.com/docs/en/skills; project constraints
- **Checked:** 2026-05-05
- **Alternatives rejected:** Do not use SQLite/Postgres/vector databases for v1. They add state-management and cleanup problems, and the project has no requirement for persistent multi-site analytics.

### ITEM-stack-9: Use Python 3.10+ as the only runtime requirement, with Python 3.14 compatibility but not exclusivity

- **Recommendation:** Target Python 3.10+ for bundled helper scripts and test on the local `python3`. Use only syntax and standard-library APIs available across 3.10–3.14. Document Python as optional but recommended: the skill can still run as pure markdown if no CSV profiling is needed.
- **Rationale:** Python is the most appropriate lightweight runtime for safe local CSV/file profiling, and standard-library-only scripts avoid package installation. Python 3.14 is current and in bugfix status in 2026, but requiring the newest interpreter would reduce portability on developer machines and CI images. Python 3.10+ is a pragmatic floor for type hints and modern stdlib behavior without being aggressive.
- **Confidence:** MEDIUM
- **Source:** Official docs/search — https://docs.python.org/3/library/csv.html; https://devguide.python.org/versions/; https://www.python.org/downloads/release/python-3144/
- **Checked:** 2026-05-05
- **Alternatives rejected:** Do not require Node as the primary runtime just because many website repos are JavaScript-based. Do not require Python 3.14 specifically; compatibility matters more than newest-version features for a helper script.

### ITEM-stack-10: Package optional evaluations as lightweight prompt scenarios, not a test framework

- **Recommendation:** Include a small `evals/` or `examples/` directory with 3–5 markdown scenarios: repo-only audit, GSC CSV opportunity analysis, Screaming Frog crawl triage, technical SEO issue prioritization, and content brief generation. Each scenario should define inputs, expected behavior, and acceptance checks. Do not add a custom evaluation runner until repeated manual testing shows value.
- **Rationale:** Anthropic recommends building evaluations before extensive documentation and testing skills with realistic usage. For this project, evaluation scenarios will reveal whether Claude activates the skill, asks for the right data, and avoids generic content generation. A markdown rubric is enough for v1 and keeps the repo dependency-free.
- **Confidence:** HIGH
- **Source:** Official docs — https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices
- **Checked:** 2026-05-05
- **Alternatives rejected:** Do not build a bespoke automated eval harness first. The unknowns are workflow and data-source fit, not algorithmic pass/fail behavior.

## Confidence Summary

| Item ID | Level | Source Type | URL/Reference |
|---------|-------|-------------|---------------|
| ITEM-stack-1 | HIGH | Official docs | https://code.claude.com/docs/en/skills; https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices |
| ITEM-stack-2 | HIGH | Official docs | https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices |
| ITEM-stack-3 | HIGH | Official docs | https://docs.python.org/3/library/csv.html |
| ITEM-stack-4 | HIGH | Official docs | https://support.google.com/webmasters/answer/12919797; https://developers.google.com/search/blog/2020/02/data-export; https://www.screamingfrog.co.uk/seo-spider/user-guide/general/; https://www.screamingfrog.co.uk/seo-spider/user-guide/tabs/ |
| ITEM-stack-5 | HIGH | Official docs | https://code.claude.com/docs/en/skills |
| ITEM-stack-6 | MEDIUM | Official docs/search | https://developer.chrome.com/docs/lighthouse/overview/; https://www.npmjs.com/package/lighthouse; https://github.com/GoogleChrome/lighthouse |
| ITEM-stack-7 | HIGH | Official docs | https://code.claude.com/docs/en/skills |
| ITEM-stack-8 | HIGH | Official docs + project constraints | https://code.claude.com/docs/en/skills; prompt project constraints |
| ITEM-stack-9 | MEDIUM | Official docs/search | https://docs.python.org/3/library/csv.html; https://devguide.python.org/versions/; https://www.python.org/downloads/release/python-3144/ |
| ITEM-stack-10 | HIGH | Official docs | https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices |
