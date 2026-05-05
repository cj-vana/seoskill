# Architecture Research: Repo-local Claude Code SEO/AEO Skill

Project: reusable Claude Code skill for SEO/AEO strategy and technical SEO workflows, intended to run from website repositories such as eventools.io.

Checked: 2026-05-05

### ITEM-architecture-1: Use one orchestrator skill with subcommands, not legacy command sprawl

- **Recommendation:** Build a single skill at `.claude/skills/seo-aeo/SKILL.md` with slash invocation `/seo-aeo` and arguments such as `audit`, `technical`, `strategy`, `brief`, `content-gap`, and `help`. Use `argument-hint: "[audit|technical|strategy|brief|content-gap] [target] [--csv path]"`. Put detailed checklists, templates, examples, and scripts in supporting files referenced by `SKILL.md`.
- **Rationale:** Claude Code custom commands have been merged into skills, and skills add supporting directories, frontmatter, auto/manual invocation control, dynamic context injection, scripts, and distribution options. A single orchestrator avoids a noisy slash menu and keeps the workflow repo-centered while still allowing mode-specific behavior through arguments. Keep `SKILL.md` concise and move long SEO references into `references/` so the active prompt does not become a permanent token burden.
- **Confidence:** HIGH
- **Source:** Official docs — https://code.claude.com/docs/en/skills
- **Checked:** 2026-05-05
- **Alternatives rejected:** Do not implement many `.claude/commands/*.md` files; they still work, but skills are the recommended current format and support bundled assets/scripts. Do not create a standalone CLI/SaaS first; the requested deliverable is a Claude Code skill.

### ITEM-architecture-2: Separate skill package files from per-repository analysis artifacts

- **Recommendation:** Package reusable instructions under `.claude/skills/seo-aeo/`, but write run outputs into a target-repo artifact tree such as `.seo-aeo/runs/${CLAUDE_SESSION_ID}/`. Use this structure:
  - `manifest.json` — detected framework, site URL, data sources, date ranges, assumptions.
  - `inputs/` — copied or referenced CSV export metadata, not necessarily raw private exports unless user approves.
  - `normalized/` — normalized GSC/search/crawl/Lighthouse records as JSON or CSV.
  - `evidence/` — repo inventory, route map, metadata map, schema extracts, sitemap/robots findings.
  - `reports/` — `seo-audit.md`, `technical-seo.md`, `aeo-strategy.md`, `content-opportunities.csv`.
  - `briefs/` — page/content briefs generated only after strategy evidence exists.
  - `logs/` — script outputs and warnings.
- **Rationale:** Skills are configuration/instructions; audit outputs are project evidence. Keeping artifacts in `.seo-aeo/` prevents generated reports from being confused with Claude configuration and makes runs reproducible. `${CLAUDE_SESSION_ID}` is available to skills and is useful for session-specific paths.
- **Confidence:** HIGH
- **Source:** Official docs — https://code.claude.com/docs/en/skills
- **Checked:** 2026-05-05
- **Alternatives rejected:** Do not write reports into `.claude/skills/seo-aeo/`; that would mix reusable skill code with target-site findings. Do not overwrite a single `seo-report.md`; multiple runs need provenance.

### ITEM-architecture-3: Start every run with input discovery and provenance capture

- **Recommendation:** The first phase must create a data manifest before analysis: current working directory, detected framework/build system, route/content directories, robots/sitemap files, metadata/schema locations, package scripts, available exports, target domain, assumptions, and user-provided business goals. If CSVs are found, classify them before use and record report type, filters, grouping, date range, and row count.
- **Rationale:** Search Console CSV exports represent the currently displayed report and may be truncated to 1,000 rows, while Search Analytics API rows can be grouped by requested dimensions and paginated up to 25,000 rows per query. Without provenance, Claude will overgeneralize from partial exports. A manifest also lets later phases distinguish source-code evidence from analytics evidence and user assumptions.
- **Confidence:** HIGH
- **Source:** Official docs — https://support.google.com/webmasters/answer/12919797 and https://developers.google.com/webmaster-tools/v1/searchanalytics/query
- **Checked:** 2026-05-05
- **Alternatives rejected:** Do not let the strategy phase read arbitrary CSVs as complete truth. Do not infer date ranges, filters, or target market when exports do not encode them; ask or mark unknown.

### ITEM-architecture-4: Use a strict phase sequence: eligibility before optimization before content briefs

- **Recommendation:** Sequence `/seo-aeo audit` as:
  1. Intake and manifest.
  2. Crawl/index eligibility: Googlebot access, HTTP 200 candidates, robots/noindex/X-Robots directives, canonical conflicts, sitemap coverage.
  3. Source-level page inventory: routes, titles, meta descriptions, headings, internal links, alt text, schema extracts.
  4. Structured data and rich-result eligibility checks.
  5. Performance/page-experience review: Search Console Core Web Vitals exports when available; Lighthouse only as lab diagnostics.
  6. Search data/opportunity analysis from GSC/API/CSV.
  7. AEO/topical strategy and query fan-out mapping.
  8. Content briefs and implementation roadmap.
- **Rationale:** Google’s AI feature guidance says no special AI-only optimization is required; indexed, crawlable, snippet-eligible, people-first content remains the foundation. Running content briefs before eligibility checks risks creating pages that cannot be crawled, indexed, or trusted.
- **Confidence:** HIGH
- **Source:** Official docs — https://developers.google.com/search/docs/appearance/ai-features and https://developers.google.com/search/docs/essentials/technical
- **Checked:** 2026-05-05
- **Alternatives rejected:** Do not begin with keyword/content generation. Do not frame AEO as separate markup or an AI-only layer. Do not treat performance or schema as substitutes for crawl/index eligibility.

### ITEM-architecture-5: Model the skill as modular check packs behind a concise orchestrator prompt

- **Recommendation:** Implement `SKILL.md` as an orchestration contract and navigation index. Put mode-specific instructions in supporting files:
  - `references/audit-sequence.md`
  - `references/technical-checks.md`
  - `references/aeo-strategy.md`
  - `references/content-brief-rubric.md`
  - `templates/report.md`
  - `templates/brief.md`
  - `templates/opportunity.csv.md`
  - `examples/sample-run.md`
  - `scripts/discover_site.py`
  - `scripts/normalize_gsc_csv.py`
  - `scripts/extract_routes.py`
- **Rationale:** Claude Code skills support supporting files and recommend keeping the main skill concise. This architecture gives Claude a stable entrypoint while preserving progressive disclosure: it loads the detailed technical or content rubric only when that mode is active.
- **Confidence:** HIGH
- **Source:** Official docs — https://code.claude.com/docs/en/skills
- **Checked:** 2026-05-05
- **Alternatives rejected:** Do not put all SEO knowledge into one large `SKILL.md`; once loaded, skill content persists across turns and may be truncated after compaction. Do not hide critical mode files without linking them from `SKILL.md`; Claude needs discoverable references.

### ITEM-architecture-6: Use optional helper scripts for deterministic extraction, not for strategy generation

- **Recommendation:** Bundle small helper scripts for deterministic tasks only: repo inventory, route extraction, metadata/schema extraction, CSV normalization, sitemap parsing, robots parsing, and optional Lighthouse invocation. Prefer Python standard library for portability; use Node only where the target framework or Lighthouse requires it. Scripts should output machine-readable JSON/CSV into `.seo-aeo/runs/<run>/normalized/` or `evidence/`.
- **Rationale:** Skills can bundle scripts and reference them with `${CLAUDE_SKILL_DIR}`. Deterministic scripts prevent Claude from missing files or hand-parsing large CSVs. Lighthouse CLI can emit JSON/HTML/CSV and audit `seo`, `performance`, `accessibility`, and `best-practices`, but it is lab data and should not replace field Search Console/Core Web Vitals evidence.
- **Confidence:** HIGH
- **Source:** Official docs — https://code.claude.com/docs/en/skills and https://github.com/GoogleChrome/lighthouse
- **Checked:** 2026-05-05
- **Alternatives rejected:** Do not generate strategic conclusions directly in scripts; keep judgment in Claude’s evidence-grounded reasoning. Do not make Lighthouse mandatory for v1 because it requires Node 22 LTS and a runnable URL/Chrome environment.

### ITEM-architecture-7: Keep tool permissions narrow and make side effects explicit

- **Recommendation:** Use conservative `allowed-tools` in the skill frontmatter, such as `Read`, `Grep`, `Glob`, and tightly scoped `Bash(python3 ${CLAUDE_SKILL_DIR}/scripts/*)` or equivalent. Do not pre-approve broad shell, network crawls, or file deletion. Use `disable-model-invocation: true` if the first version writes artifacts or runs scripts automatically; otherwise make automatic invocation read-only and require user approval before writing `.seo-aeo/` outputs.
- **Rationale:** Claude Code `allowed-tools` pre-approves tools but does not restrict all other tools. Project skills can grant broad tool access after trust, so a reusable SEO skill should minimize implicit permissions. SEO workflows may inspect many files and possibly private CSV exports; explicit side-effect boundaries protect user trust.
- **Confidence:** HIGH
- **Source:** Official docs — https://code.claude.com/docs/en/skills
- **Checked:** 2026-05-05
- **Alternatives rejected:** Do not use `allowed-tools: Bash(*)` or unrestricted write permissions. Do not let Claude automatically run network crawls, install packages, or modify site code as part of an audit unless the user requests implementation.

### ITEM-architecture-8: Define a normalized evidence model before reports

- **Recommendation:** Normalize findings into a common issue/opportunity schema before writing human reports:
  - `id`
  - `type` (`crawlability`, `indexability`, `metadata`, `internal-linking`, `schema`, `cwv`, `content`, `aeo-opportunity`)
  - `severity` (`critical`, `high`, `medium`, `low`, `info`)
  - `url_or_route`
  - `file_refs`
  - `evidence`
  - `source_type` (`repo`, `csv`, `api`, `lighthouse`, `user`, `inferred`)
  - `confidence`
  - `recommended_fix`
  - `owner_phase`
- **Rationale:** SEO/AEO analysis blends repository facts, partial exports, lab reports, and user goals. A normalized evidence model prevents mixing high-confidence source findings with low-confidence opportunities. It also allows CSV outputs for prioritization and Markdown reports for explanation.
- **Confidence:** MEDIUM
- **Source:** Synthesis from official docs — https://developers.google.com/search/docs/essentials/technical, https://support.google.com/webmasters/answer/12919797, and https://github.com/GoogleChrome/lighthouse
- **Checked:** 2026-05-05
- **Alternatives rejected:** Do not produce only narrative prose; users need sortable issue/opportunity tables. Do not produce only CSV; strategy and caveats need human-readable context.

### ITEM-architecture-9: Report structured data as two separate layers: Schema.org validity and Google rich-result eligibility

- **Recommendation:** The technical report should separate generic schema extraction/validity from Google rich-result eligibility. For each page/template, capture detected JSON-LD/microdata/RDFa where feasible, schema type, visible-content alignment risks, Google-supported rich-result type if applicable, validation status, warnings, and recommended fix.
- **Rationale:** Google’s structured data docs distinguish rich-result testing from general Schema.org validation. Valid schema alone does not guarantee rich-result eligibility, and Google’s AI feature guidance warns that structured data should match visible page content; there is no special AI schema to add for AEO.
- **Confidence:** HIGH
- **Source:** Official docs — https://developers.google.com/search/docs/appearance/structured-data and https://developers.google.com/search/docs/appearance/ai-features
- **Checked:** 2026-05-05
- **Alternatives rejected:** Do not recommend “AEO schema” or hidden machine-only markup. Do not mark a page as rich-result-ready based solely on Schema.org validity.

### ITEM-architecture-10: Treat Core Web Vitals as field-first, lab-assisted evidence

- **Recommendation:** In reports, separate Core Web Vitals field data from Lighthouse lab diagnostics. If Search Console/CrUX exports are available, report LCP, INP, and CLS against Google thresholds with source/date/device grouping. If only Lighthouse is available, label it “lab diagnostic” and use it for debugging hypotheses, not sitewide performance conclusions.
- **Rationale:** Google frames Core Web Vitals around real-world user experience: LCP <= 2.5s, INP < 200ms, CLS < 0.1. Lighthouse performance can vary and models a controlled environment; it is useful for diagnostics but not equivalent to field data.
- **Confidence:** HIGH
- **Source:** Official docs — https://developers.google.com/search/docs/appearance/core-web-vitals and https://github.com/GoogleChrome/lighthouse
- **Checked:** 2026-05-05
- **Alternatives rejected:** Do not use one Lighthouse run as proof of Core Web Vitals status. Do not combine field and lab scores into one severity without labeling source and confidence.

### ITEM-architecture-11: Make content briefs people-first and evidence-gated

- **Recommendation:** `/seo-aeo brief` should require or derive: target audience, user need, existing URL or proposed URL, evidence sources, SERP/search-data insight if available, original contribution, author/reviewer trust signals, outline, internal links, schema candidates, and QA checklist. If these inputs are missing, Claude should ask questions or produce a draft marked incomplete rather than generating generic content.
- **Rationale:** Google’s helpful content guidance emphasizes people-first value, original insight/experience, trust, clear “who/how/why,” and avoiding search-engine-first mass content. This project explicitly should not become a generic content generator; briefs should be strategic implementation specs for useful pages.
- **Confidence:** HIGH
- **Source:** Official docs — https://developers.google.com/search/docs/fundamentals/creating-helpful-content
- **Checked:** 2026-05-05
- **Alternatives rejected:** Do not generate full articles by default. Do not target trending keywords without audience relevance. Do not use word-count targets or “AI answer engine hacks” as brief requirements.

### ITEM-architecture-12: Use subagents only for isolated exploration, not the main orchestration path

- **Recommendation:** Keep the primary `/seo-aeo` skill inline so it can use the user’s goals and conversation context. Optionally add forked helper skills or custom subagents for large, isolated scans such as “map all routes,” “inspect schema across templates,” or “summarize CSV exports.” Each subagent should return concise findings into the evidence model.
- **Rationale:** Claude Code skills can run in a forked subagent with `context: fork`, but forked skills do not have access to the full conversation history and only make sense with explicit tasks. Subagents are useful to preserve context during noisy repository exploration, but the final SEO/AEO synthesis needs the user’s business context.
- **Confidence:** HIGH
- **Source:** Official docs — https://code.claude.com/docs/en/sub-agents and https://code.claude.com/docs/en/skills
- **Checked:** 2026-05-05
- **Alternatives rejected:** Do not run the entire SEO strategist workflow in a forked context; it may lose intake nuance. Do not use subagents for tasks requiring direct user clarification.

### ITEM-architecture-13: Detect repo SEO signals at framework/template boundaries

- **Recommendation:** The discovery module should map likely framework conventions before checks: Next.js metadata APIs, Astro content collections, Remix/React Router routes, static `public/robots.txt`, `public/sitemap.xml`, MD/MDX frontmatter, CMS data files, schema components, and build scripts. Findings should point to templates/components as well as generated URLs when possible.
- **Rationale:** In a repository-centered workflow, the actionable fix is usually in a route template, metadata helper, content collection, or build script rather than an individual rendered URL. Google’s SEO Starter Guide emphasizes site structure, internal links, titles, snippets, images, videos, and duplicate/canonical URLs, all of which often map to shared source-level patterns.
- **Confidence:** MEDIUM
- **Source:** Official docs plus project synthesis — https://developers.google.com/search/docs/fundamentals/seo-starter-guide
- **Checked:** 2026-05-05
- **Alternatives rejected:** Do not audit only rendered pages if the repo is available; that misses root-cause templates. Do not assume eventools.io’s framework until the skill is run inside that repo.

### ITEM-architecture-14: Make technical SEO checks canonical/sitemap-aware by design

- **Recommendation:** The technical check pack should include dedicated modules for sitemap generation, canonical signals, redirects, `robots.txt`, and internal-link alignment. Reports should flag conflicts between canonical tags, sitemap URLs, redirects, HTTPS variants, `hreflang`, and internal links. Sitemap checks should verify absolute canonical URLs, UTF-8, size/URL count limits, meaningful `lastmod`, sitemap indexes for large sites, and `robots.txt` discovery.
- **Rationale:** Google treats redirects, `rel="canonical"`, and sitemap inclusion as canonicalization signals that can stack; conflicting signals create ambiguous preferred URLs. Sitemap guidance has concrete constraints: supported formats, 50MB/50,000 URL limits, absolute canonical URLs, accurate `lastmod`, and ignored `priority`/`changefreq`.
- **Confidence:** HIGH
- **Source:** Official docs — https://developers.google.com/search/docs/crawling-indexing/consolidate-duplicate-urls and https://developers.google.com/search/docs/crawling-indexing/sitemaps/build-sitemap
- **Checked:** 2026-05-05
- **Alternatives rejected:** Do not treat sitemap presence as sufficient. Do not use `robots.txt`, URL removal, fragments, or `noindex` as canonicalization substitutes.

## Recommended Skill File Architecture

```text
.claude/skills/seo-aeo/
├── SKILL.md
├── references/
│   ├── audit-sequence.md
│   ├── technical-checks.md
│   ├── aeo-strategy.md
│   ├── content-brief-rubric.md
│   └── data-sources.md
├── templates/
│   ├── report.md
│   ├── technical-issue.csv.md
│   ├── opportunity.csv.md
│   └── content-brief.md
├── examples/
│   └── sample-run.md
└── scripts/
    ├── discover_site.py
    ├── extract_routes.py
    ├── extract_metadata.py
    ├── parse_sitemap.py
    ├── parse_robots.py
    └── normalize_gsc_csv.py
```

## Recommended Run Artifact Architecture

```text
.seo-aeo/runs/<session-or-timestamp>/
├── manifest.json
├── inputs/
├── normalized/
│   ├── search_console_performance.csv
│   ├── pages.csv
│   └── lighthouse.json
├── evidence/
│   ├── repo_inventory.json
│   ├── route_map.json
│   ├── metadata_map.json
│   ├── internal_links.json
│   ├── schema_extracts.json
│   ├── robots_findings.json
│   └── sitemap_findings.json
├── reports/
│   ├── seo-audit.md
│   ├── technical-seo.md
│   ├── aeo-strategy.md
│   ├── issues.csv
│   └── opportunities.csv
├── briefs/
└── logs/
```

## Confidence Summary

| Item ID | Level | Source Type | URL/Reference |
|---------|-------|-------------|---------------|
| ITEM-architecture-1 | HIGH | Official docs | https://code.claude.com/docs/en/skills |
| ITEM-architecture-2 | HIGH | Official docs | https://code.claude.com/docs/en/skills |
| ITEM-architecture-3 | HIGH | Official docs | https://support.google.com/webmasters/answer/12919797; https://developers.google.com/webmaster-tools/v1/searchanalytics/query |
| ITEM-architecture-4 | HIGH | Official docs | https://developers.google.com/search/docs/appearance/ai-features; https://developers.google.com/search/docs/essentials/technical |
| ITEM-architecture-5 | HIGH | Official docs | https://code.claude.com/docs/en/skills |
| ITEM-architecture-6 | HIGH | Official docs | https://code.claude.com/docs/en/skills; https://github.com/GoogleChrome/lighthouse |
| ITEM-architecture-7 | HIGH | Official docs | https://code.claude.com/docs/en/skills |
| ITEM-architecture-8 | MEDIUM | Synthesis from official docs | https://developers.google.com/search/docs/essentials/technical; https://support.google.com/webmasters/answer/12919797; https://github.com/GoogleChrome/lighthouse |
| ITEM-architecture-9 | HIGH | Official docs | https://developers.google.com/search/docs/appearance/structured-data; https://developers.google.com/search/docs/appearance/ai-features |
| ITEM-architecture-10 | HIGH | Official docs | https://developers.google.com/search/docs/appearance/core-web-vitals; https://github.com/GoogleChrome/lighthouse |
| ITEM-architecture-11 | HIGH | Official docs | https://developers.google.com/search/docs/fundamentals/creating-helpful-content |
| ITEM-architecture-12 | HIGH | Official docs | https://code.claude.com/docs/en/sub-agents; https://code.claude.com/docs/en/skills |
| ITEM-architecture-13 | MEDIUM | Official docs plus project synthesis | https://developers.google.com/search/docs/fundamentals/seo-starter-guide |
| ITEM-architecture-14 | HIGH | Official docs | https://developers.google.com/search/docs/crawling-indexing/consolidate-duplicate-urls; https://developers.google.com/search/docs/crawling-indexing/sitemaps/build-sitemap |
