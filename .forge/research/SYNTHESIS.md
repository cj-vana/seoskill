# Research Synthesis

## Status
- Files synthesized: stack.md, pitfalls.md, architecture.md, prior-art.md, codex-analysis.md, PROJECT.md
- Files missing: none
- Overall confidence: HIGH

## Executive Summary
This project should be built as a reusable Claude Code skill for repo-centered SEO/AEO strategy, technical SEO auditing, CSV-assisted opportunity analysis, and content brief generation. The proven implementation path is not a SaaS, dashboard, or generic content generator; it is a concise `SKILL.md` orchestrator backed by focused markdown workflows, reusable templates, and a very small set of deterministic helper scripts for file/CSV profiling.

The recommended approach is a single skill under `.claude/skills/seo-aeo/` or `.claude/skills/seo-aeo-strategist/`, with mode arguments such as `audit`, `technical`, `strategy`, `content-gap`, and `brief`. Every run should start with discovery and provenance capture, then proceed through crawl/index eligibility, repository inventory, structured data, performance evidence, search/export analysis, AEO strategy, and only then content briefs. Outputs should be local Markdown/JSON/CSV artifacts, preferably under `.seo-aeo/runs/<session-or-timestamp>/`, with raw analytics exports handled carefully and never committed by default.

The top risks are AI-slop content generation, hallucinated SEO claims, malformed CSV interpretation, sensitive analytics leakage, prompt injection from repo/CSV content, and contradictory indexability recommendations. Mitigation should be designed into the skill: evidence labels, privacy screening, prompt-injection warnings, schema-flexible CSV profiling, conservative tool permissions, field-first Core Web Vitals guidance, and people-first brief gates. Prior art strongly supports leveraging existing tools as evidence sources rather than rebuilding them: Screaming Frog/Sitebulb for audit coverage patterns, Lighthouse/Unlighthouse for optional lab evidence, Search Console exports/API/Bulk Export for demand evidence, Schema.org/Google rich result tools for validation, and Content Harmony/Frase-style brief structures without copying their generic content generation behavior.

## Key Decisions (resolved by research)

1. **Deliver as a Claude Code skill, not a standalone app.** The requested deliverable and official Claude Code skill conventions point to a project/personal skill package with `SKILL.md` and supporting files. Source refs: ITEM-stack-1, ITEM-architecture-1, ITEM-prior-art-1.
2. **Use one orchestrator skill with modes, not many commands.** A single entrypoint keeps invocation simple and avoids slash-command sprawl while still supporting audit, technical, strategy, content-gap, and brief workflows. Source refs: ITEM-architecture-1, ITEM-stack-2.
3. **Keep the core markdown-first.** The durable value is procedural guidance, checklists, rubrics, output contracts, and templates; scripts should only handle deterministic extraction/profiling. Source refs: ITEM-stack-2, ITEM-architecture-5, ITEM-architecture-6.
4. **Start every workflow with manifest/provenance capture.** The skill must record framework, routes, data sources, CSV provenance, assumptions, target domain, date ranges, and filters before analysis. Source refs: ITEM-architecture-3, ITEM-pitfalls-3, ITEM-pitfalls-11, ITEM-prior-art-16.
5. **Run eligibility before optimization and briefs.** Crawlability, indexability, canonical, robots, sitemap, schema, and page-experience checks should precede AEO/content opportunity work. Source refs: ITEM-architecture-4, ITEM-pitfalls-8, ITEM-prior-art-13.
6. **Default to local artifacts, no database.** Reports, issues, opportunities, manifests, and briefs should be written as Markdown/JSON/CSV, not stored in SQLite/Postgres/vector DBs or a service. Source refs: ITEM-stack-8, ITEM-architecture-2.
7. **Do not bundle a crawler or Lighthouse runtime in v1.** Accept outputs from existing tools and optionally guide the user to run them, but avoid heavyweight default dependencies and network/browser side effects. Source refs: ITEM-stack-5, ITEM-stack-6, ITEM-prior-art-4, ITEM-prior-art-5.
8. **Treat content as brief-first, not publish-ready generation.** The skill should produce evidence-backed briefs, opportunity maps, and editorial checklists rather than mass AI articles. Source refs: ITEM-architecture-11, ITEM-pitfalls-1, ITEM-pitfalls-6, ITEM-prior-art-10, ITEM-prior-art-11.
9. **Separate Schema.org validity from Google rich-result eligibility.** Reports should distinguish generic structured-data validity, Google-supported rich result eligibility, and visible-content parity. Source refs: ITEM-architecture-9, ITEM-pitfalls-7, ITEM-prior-art-15.
10. **Treat AEO as search-foundation-plus, not a magic separate layer.** Google AI features guidance says normal Search foundations remain central; optional artifacts such as `llms.txt` should not be presented as ranking levers. Source refs: ITEM-architecture-4, ITEM-prior-art-12, ITEM-prior-art-13.

## Questions for User

### Q-1: What should the first version optimize for: technical audit, content opportunity analysis, content briefs, or a complete end-to-end workflow?

- **Category:** scope
- **Why it matters:** The current project ambition includes all core areas, but the first implementation plan needs a manageable MVP sequence.
- **Default recommendation:** Build an end-to-end but shallow v1: manifest, repo audit workflow, CSV profiler, technical report template, opportunity report template, and brief template; defer advanced integrations.
- **Source refs:** ITEM-stack-1, ITEM-stack-2, ITEM-architecture-4, ITEM-pitfalls-12
- **Priority:** HIGH

### Q-2: Which CSV/export sources must v1 support first?

- **Category:** technical
- **Why it matters:** GSC, GA4, Screaming Frog, Ahrefs, Semrush, and custom sheets have different schemas, limits, filters, and risks.
- **Default recommendation:** Support Google Search Console and Screaming Frog-style exports first, plus a generic CSV profiling mode that preserves unknown columns and asks for confirmation.
- **Source refs:** ITEM-stack-3, ITEM-stack-4, ITEM-pitfalls-3, ITEM-pitfalls-11, ITEM-prior-art-16, ITEM-prior-art-17
- **Priority:** HIGH

### Q-3: Should the skill ever edit the target website repository, or only produce analysis artifacts and implementation briefs?

- **Category:** risk
- **Why it matters:** Automated edits to metadata, canonicals, schema, redirects, internal links, or content can be useful but can also create SEO regressions.
- **Default recommendation:** v1 should be analysis-only by default; allow implementation patches only when the user explicitly asks after reviewing findings.
- **Source refs:** ITEM-architecture-7, ITEM-pitfalls-8, ITEM-pitfalls-12
- **Priority:** HIGH

### Q-4: Where should generated artifacts live, and should they be git-tracked?

- **Category:** constraints
- **Why it matters:** SEO reports and CSV summaries may contain private analytics, commercial strategy, query strings, or PII.
- **Default recommendation:** Write sanitized artifacts to `.seo-aeo/runs/<session-or-timestamp>/`; never store raw exports there unless approved; recommend `.gitignore` for raw inputs and sensitive run artifacts.
- **Source refs:** ITEM-architecture-2, ITEM-stack-8, ITEM-pitfalls-4
- **Priority:** HIGH

### Q-5: What are the primary business goals for eventools.io or the first target site?

- **Category:** scope
- **Why it matters:** Prioritization differs for event signups, qualified leads, local/event discovery, traffic growth, authority building, technical cleanup, or conversion optimization.
- **Default recommendation:** Assume the goal is qualified organic growth that supports event discovery/signups, with technical cleanup prioritized before new content expansion.
- **Source refs:** ITEM-architecture-3, ITEM-architecture-11, ITEM-pitfalls-6
- **Priority:** HIGH

### Q-6: Which markets, languages, and localization requirements matter first?

- **Category:** constraints
- **Why it matters:** Hreflang, localized URL structure, market-specific keyword exports, and content briefs require explicit locale assumptions.
- **Default recommendation:** Default to one primary language/market and avoid hreflang recommendations unless the site has stable localized URL patterns.
- **Source refs:** ITEM-pitfalls-9, ITEM-architecture-14
- **Priority:** MEDIUM

### Q-7: What AEO surface should the skill emphasize: Google AI features, ChatGPT/Perplexity-style discovery, general answer-readiness, or AI crawler policy?

- **Category:** technical
- **Why it matters:** AEO can mean many things, and official Google guidance warns against AI-only optimization claims.
- **Default recommendation:** Emphasize general answer-readiness, crawlability, snippet eligibility, entity clarity, useful structured text, and optional AI crawler policy checks; do not promise AI Overview inclusion.
- **Source refs:** ITEM-prior-art-13, ITEM-prior-art-14, ITEM-pitfalls-2, ITEM-pitfalls-6
- **Priority:** HIGH

### Q-8: Should `llms.txt` be included as a supported optional artifact?

- **Category:** prior-art
- **Why it matters:** `llms.txt` may be useful for curated LLM-readable resources, but it is not an official ranking requirement.
- **Default recommendation:** Include an optional `llms.txt` assessment/template in AEO guidance, clearly labeled as experimental/curation-oriented rather than a ranking lever.
- **Source refs:** ITEM-prior-art-12, ITEM-prior-art-13
- **Priority:** LOW

### Q-9: What level of dependency friction is acceptable for helper scripts?

- **Category:** technical
- **Why it matters:** Research disagrees between a dependency-free stdlib script and a richer Python stack with pandas/DuckDB/Pydantic/Typer.
- **Default recommendation:** Use Python 3.10+ standard library only for v1; document optional future upgrades for large exports or more formal schemas.
- **Source refs:** ITEM-stack-3, ITEM-stack-9, codex-analysis, ITEM-architecture-6
- **Priority:** HIGH

### Q-10: Should optional external tools be integrated by recommendation only or with runnable helper workflows?

- **Category:** prior-art
- **Why it matters:** Lighthouse, Unlighthouse, Screaming Frog, SiteOne, LibreCrawl, and seofor.dev already solve parts of crawling and lab auditing, but bundling or installing them adds side effects.
- **Default recommendation:** v1 should ingest/read their outputs and document when to use them; do not install or run them automatically.
- **Source refs:** ITEM-stack-5, ITEM-stack-6, ITEM-prior-art-2, ITEM-prior-art-4, ITEM-prior-art-5, ITEM-prior-art-7, ITEM-prior-art-9
- **Priority:** MEDIUM

### Q-11: What should the final skill name and invocation be?

- **Category:** ux
- **Why it matters:** Research recommends both `seo-aeo` for short invocation and `seo-aeo-strategist` for descriptive packaging.
- **Default recommendation:** Use `.claude/skills/seo-aeo/` for a concise `/seo-aeo` invocation; describe it as an SEO/AEO strategist in frontmatter and docs.
- **Source refs:** ITEM-stack-1, ITEM-architecture-1
- **Priority:** MEDIUM

### Q-12: What report outputs should be generated by default?

- **Category:** ux
- **Why it matters:** Users may need executive Markdown, sortable CSV queues, implementation briefs, GitHub/Linear issues, or stakeholder summaries.
- **Default recommendation:** Generate Markdown reports plus CSV issue/opportunity queues; defer GitHub/Linear issue creation until explicitly requested.
- **Source refs:** ITEM-architecture-2, ITEM-architecture-8, ITEM-prior-art-2, ITEM-prior-art-3, codex-analysis
- **Priority:** HIGH

### Q-13: How strict should the content-generation boundary be?

- **Category:** risk
- **Why it matters:** The project explicitly should not become a generic content generator, and scaled AI content is a critical pitfall.
- **Default recommendation:** Generate briefs, outlines, QA rubrics, answer modules, and implementation notes; do not generate publish-ready articles unless the user makes a separate explicit request.
- **Source refs:** ITEM-pitfalls-1, ITEM-pitfalls-6, ITEM-architecture-11, ITEM-prior-art-10, ITEM-prior-art-11
- **Priority:** HIGH

### Q-14: Should v1 include eval/example scenarios for validating the skill?

- **Category:** technical
- **Why it matters:** Skills are workflow artifacts; realistic scenarios help verify that Claude asks the right questions and avoids unsafe/generic recommendations.
- **Default recommendation:** Include 3-5 markdown examples/evals: repo-only audit, GSC CSV profiling, Screaming Frog triage, technical issue prioritization, and content brief generation.
- **Source refs:** ITEM-stack-10, ITEM-architecture-5
- **Priority:** MEDIUM

### Q-15: What privacy/redaction standard should be applied to analytics and query exports?

- **Category:** risk
- **Why it matters:** Search/analytics exports can contain emails, phone numbers, tokens, customer identifiers, query parameters, and commercially sensitive terms.
- **Default recommendation:** Apply conservative redaction and summarize sensitive observations without reproducing raw values; ask before reading or copying large/private exports.
- **Source refs:** ITEM-pitfalls-4, ITEM-pitfalls-5, ITEM-architecture-7
- **Priority:** HIGH

## Technical Direction

### Stack

- **Primary deliverable:** Claude Code project skill with required `SKILL.md` and supporting files. Default path should be `.claude/skills/seo-aeo/` unless the user prefers the longer `seo-aeo-strategist` name. Source refs: ITEM-stack-1, ITEM-architecture-1, ITEM-prior-art-1.
- **Core format:** Markdown-first workflows, reference packs, templates, and examples. Keep `SKILL.md` concise and navigational, with progressive disclosure into `workflows/`, `reference/`, `templates/`, and `examples/`. Source refs: ITEM-stack-2, ITEM-architecture-5.
- **Helper scripts:** Use Python 3.10+ standard library for v1. The highest-value initial script is `scripts/profile_csv.py` for dialect/header/export profiling and safe summaries. Consider repo-discovery scripts only if markdown-guided Claude Code inspection proves too inconsistent. Source refs: ITEM-stack-3, ITEM-stack-9, ITEM-architecture-6.
- **Dependencies:** No mandatory npm, browser, pandas, DuckDB, database, or service dependencies in v1. Codex supplemental analysis recommended pandas/DuckDB/Pydantic/Typer/Rich for richer analysis, but the Claude research favors lower installation friction. Treat those as future optional enhancements, not the default stack. Source refs: ITEM-stack-3, ITEM-stack-6, ITEM-stack-8, codex-analysis.
- **External evidence:** Support reading outputs from Search Console, Screaming Frog, Lighthouse, Unlighthouse, SiteOne, LibreCrawl, Ahrefs, Semrush, or custom CSVs when provided. Do not install or run external crawlers by default. Source refs: ITEM-stack-4, ITEM-stack-5, ITEM-stack-6, ITEM-prior-art-2 through ITEM-prior-art-9, ITEM-prior-art-16, ITEM-prior-art-17.
- **Permissions:** Keep tool permissions conservative. Omit broad `allowed-tools` grants in v1 or restrict any preapproval to read-only/narrow script execution. Source refs: ITEM-stack-7, ITEM-architecture-7, ITEM-pitfalls-5.

### Architecture

Recommended skill package:

```text
.claude/skills/seo-aeo/
├── SKILL.md
├── workflows/
│   ├── audit.md
│   ├── technical-seo.md
│   ├── aeo-strategy.md
│   ├── content-gap.md
│   └── content-brief.md
├── reference/
│   ├── data-sources.md
│   ├── evidence-model.md
│   ├── technical-checks.md
│   ├── schema-guidance.md
│   ├── cwv-guidance.md
│   └── privacy-and-security.md
├── templates/
│   ├── manifest.md
│   ├── seo-audit-report.md
│   ├── technical-issue.csv.md
│   ├── opportunity.csv.md
│   └── content-brief.md
├── scripts/
│   └── profile_csv.py
└── examples/
    ├── repo-only-audit.md
    ├── gsc-csv-analysis.md
    ├── screaming-frog-triage.md
    └── content-brief.md
```

Recommended run artifact architecture:

```text
.seo-aeo/runs/<session-or-timestamp>/
├── manifest.json
├── inputs/
├── normalized/
├── evidence/
├── reports/
│   ├── seo-audit.md
│   ├── technical-seo.md
│   ├── aeo-strategy.md
│   ├── issues.csv
│   └── opportunities.csv
├── briefs/
└── logs/
```

Recommended data flow:

1. Intake and manifest creation.
2. Repo/framework/source inventory.
3. Crawl/index eligibility and canonical/sitemap/robots checks.
4. Metadata, headings, internal links, image, schema, and content extraction.
5. Optional CSV/tool output profiling and normalization.
6. Structured evidence model creation.
7. Issue/opportunity scoring by severity, impact, confidence, and effort.
8. Markdown reports and CSV queues.
9. Evidence-gated content/AEO briefs.
10. Optional implementation and verification only after user approval.

### Prior Art to Leverage

- **Claude Code skills:** Use official skill conventions for packaging, invocation, supporting files, arguments, and optional tool preapproval. Source refs: ITEM-prior-art-1.
- **Screaming Frog and Sitebulb:** Use their audit coverage and prioritization style as benchmarks; ingest exports when available rather than rebuilding a crawler. Source refs: ITEM-prior-art-2, ITEM-prior-art-3.
- **Lighthouse and Unlighthouse:** Use as optional lab/performance evidence sources, especially for site-wide Lighthouse reporting, while keeping field CWV data separate. Source refs: ITEM-prior-art-4, ITEM-prior-art-5, ITEM-architecture-10.
- **SiteOne, LibreCrawl, MCP-SEO, seofor.dev:** Borrow concepts such as developer-native audit flows, structured JSON/Markdown outputs, local/staging crawling, and AI-readable remediation; do not reuse code without license review. Source refs: ITEM-prior-art-6, ITEM-prior-art-7, ITEM-prior-art-8, ITEM-prior-art-9.
- **Content Harmony and Frase:** Use repeatable brief structure, intent analysis, topical gaps, questions, internal links, and brand/editorial instructions; avoid generic AI article generation. Source refs: ITEM-prior-art-10, ITEM-prior-art-11.
- **Google AI features guidance:** Ground AEO recommendations in crawlability, indexability, snippet eligibility, helpful content, structured visible text, and page experience. Source refs: ITEM-prior-art-13.
- **AI crawler controls:** Audit robots/user-agent treatment for Google, OpenAI, Anthropic, and other bots, but ask the user’s policy preference before recommending changes. Source refs: ITEM-prior-art-14.
- **Schema.org Validator and Google Rich Results Test:** Treat validation outputs as evidence and separate generic schema validity from Google rich-result eligibility. Source refs: ITEM-prior-art-15.
- **Search Console and Ahrefs exports:** Support manual CSV ingestion first; add API/BigQuery workflows later if needed and credential-aware. Source refs: ITEM-prior-art-16, ITEM-prior-art-17.

## Detailed Planning Implications

1. **Scaffold first, then fill workflows.** The implementation plan should begin by creating `.claude/skills/seo-aeo/` with `SKILL.md`, `workflows/`, `reference/`, `templates/`, `scripts/`, and `examples/`.
2. **Keep `SKILL.md` short and route-based.** It should define purpose, invocation examples, allowed modes, default phase order, evidence rules, privacy rules, and links to detailed workflow files. It should not contain all SEO knowledge.
3. **Define a manifest contract before report templates.** The first reusable template should capture site/repo context, business goals, target domain, framework, data sources, CSV metadata, assumptions, and risk notes.
4. **Create an evidence model before issue scoring.** Use fields such as `id`, `type`, `severity`, `url_or_route`, `file_refs`, `evidence`, `source_type`, `confidence`, `recommended_fix`, and `owner_phase`.
5. **Implement CSV profiling as the only mandatory script.** `profile_csv.py` should use stdlib only, handle CSV/TSV dialect detection, BOM/newline safety, large fields, duplicate headers, row counts, sample columns, likely source classification, PII-pattern warnings, and JSON/Markdown output.
6. **Do not parse raw analytics in Claude context.** The skill should ask to run the profiler or inspect a small sample/summary before analysis.
7. **Workflow sequencing must be encoded explicitly.** The audit workflow must force eligibility and technical checks before content/AEO recommendations.
8. **Make side effects opt-in.** Writing `.seo-aeo/` reports, copying input metadata, running scripts, running builds, installing tools, crawling live URLs, or editing target code should require clear user approval.
9. **Use report templates that support triage.** Markdown reports should include executive summary, evidence table, priority queue, assumptions, gaps, and verification steps; CSV templates should be sortable by severity/impact/effort/confidence.
10. **Include security guidance as a reference file.** Prompt injection and analytics privacy should be visible in the core skill instructions and expanded in `reference/privacy-and-security.md`.
11. **Design briefs as implementation specs.** The brief template should require target audience, user need, evidence, existing/proposed URL, internal links, original value, schema candidates, trust signals, outline, QA checklist, and incomplete-data flags.
12. **Add examples/evals for validation.** Use markdown scenarios to test skill activation, question-asking, CSV caution, technical prioritization, and anti-generic-content behavior.
13. **Plan future extension points, not v1 complexity.** Leave room for optional `discover_site.py`, `extract_routes.py`, Pydantic schemas, pandas/DuckDB, Lighthouse wrappers, and GitHub issue creation, but avoid adding them until the base workflow is proven.

## Risk Register

| Priority | Risk | Severity | Mitigation | Source refs |
|----------|------|----------|------------|-------------|
| 1 | Skill becomes a scaled AI content generator | CRITICAL | Brief-first defaults, human review gate, anti-scale rule, unique value requirement | ITEM-pitfalls-1, ITEM-pitfalls-6 |
| 2 | Hallucinated or overclaimed SEO/AEO advice | CRITICAL | Evidence tiers, confidence labels, official-source grounding, no ranking guarantees | ITEM-pitfalls-2, ITEM-prior-art-13 |
| 3 | CSV ambiguity corrupts strategy | CRITICAL | Mandatory profiling, provenance metadata, flexible column mapping, confirmation for unknown schemas | ITEM-pitfalls-3, ITEM-pitfalls-11, ITEM-stack-4 |
| 4 | Analytics/Search Console data leakage | CRITICAL | Privacy screen, redaction, no raw exports in git, sanitized summaries, approval before reading sensitive files | ITEM-pitfalls-4 |
| 5 | Prompt injection from repo files or CSV cells | CRITICAL | Treat repo/page/CSV content as data only, quote/summarize untrusted text, require approvals for commands | ITEM-pitfalls-5, ITEM-architecture-7 |
| 6 | Contradictory indexability/canonical recommendations | CRITICAL | Separate robots/noindex/canonical/sitemap purposes; require rendered verification and signal alignment | ITEM-pitfalls-8, ITEM-architecture-14 |
| 7 | Schema duplication or visible-content mismatch | MODERATE | Audit existing schema first, require visible parity, stable IDs, rich-result eligibility separation | ITEM-pitfalls-7, ITEM-architecture-9, ITEM-prior-art-15 |
| 8 | Hreflang/canonical conflicts | MODERATE | Only recommend hreflang with stable localized patterns; audit reciprocal clusters and canonical alignment | ITEM-pitfalls-9 |
| 9 | Generic Core Web Vitals advice | MODERATE | Field-first evidence, separate Lighthouse lab diagnostics, map fixes to LCP/INP/CLS and templates | ITEM-pitfalls-10, ITEM-architecture-10 |
| 10 | One-shot audit with no execution path | MODERATE | Findings include owner action, files/routes, effort, verification, and optional implementation phase | ITEM-pitfalls-12, ITEM-architecture-8 |

## Conflicts & Tradeoffs

1. **Skill name: concise vs descriptive.**
   - Side A: Use `.claude/skills/seo-aeo-strategist/` for descriptive packaging. Refs: ITEM-stack-1.
   - Side B: Use `.claude/skills/seo-aeo/` and `/seo-aeo` for concise invocation. Refs: ITEM-architecture-1.
   - Resolution: Default to `.claude/skills/seo-aeo/` for UX; include “SEO/AEO strategist” in description/frontmatter.

2. **Dependency-free v1 vs richer Python analytics stack.**
   - Side A: Use Python stdlib only; avoid pandas/DuckDB/openpyxl by default. Refs: ITEM-stack-3, ITEM-stack-9.
   - Side B: Codex supplemental analysis recommends pandas, DuckDB, Pydantic, Typer, Rich, BeautifulSoup, extruct, Jinja, and pytest.
   - Resolution: Use stdlib-only v1 to minimize friction; treat richer stack as future optional enhancement for heavy exports or formal schemas.

3. **Repo-local inspection vs bundled crawler/scripts.**
   - Side A: Rely on Claude Code tools and avoid bundling a crawler initially. Refs: ITEM-stack-5, ITEM-stack-6.
   - Side B: Architecture suggests multiple deterministic scripts for route, metadata, sitemap, robots, schema, and CSV extraction. Refs: ITEM-architecture-5, ITEM-architecture-6.
   - Resolution: Start with markdown-guided repo inspection plus one CSV profiler; add deterministic extraction scripts only after the workflow exposes repeated misses.

4. **No `allowed-tools` vs narrow tool preapproval.**
   - Side A: Omit `allowed-tools` initially. Refs: ITEM-stack-7.
   - Side B: Use conservative narrow preapproval for read/profile scripts if needed. Refs: ITEM-architecture-7.
   - Resolution: Omit broad grants; if adding later, restrict to specific read-only/profile commands and document side effects.

5. **Artifacts simple vs structured run tree.**
   - Side A: Store outputs as simple local Markdown/CSV/JSON paths such as `seo-audit.md` or `.seo-skill/analysis.json`. Refs: ITEM-stack-8.
   - Side B: Use `.seo-aeo/runs/<session>/` with manifest, inputs, normalized, evidence, reports, briefs, and logs. Refs: ITEM-architecture-2.
   - Resolution: Use structured `.seo-aeo/runs/<session-or-timestamp>/` for reproducibility, while keeping generated files plain Markdown/JSON/CSV.

## Confidence Assessment

| Dimension | Status | Confidence | Notes |
|-----------|--------|------------|-------|
| stack | complete | HIGH | Strong agreement on Claude Code skill, markdown-first design, no default crawler/database, stdlib CSV profiler. |
| pitfalls | complete | HIGH | Clear critical risks: AI slop, hallucinated claims, CSV ambiguity, data leakage, prompt injection, indexability conflicts. |
| architecture | complete | HIGH | Strong phase sequencing, artifact model, evidence model, schema/CWV separation, conservative permissions. |
| prior-art | complete | HIGH | Broad coverage of official docs, commercial/open-source crawlers, content brief tools, AEO guidance, AI crawler controls, validators, exports. |
| codex-analysis | complete | MEDIUM | Useful supplemental perspective, especially prior-art and richer Python stack; not treated as a review and not used to override lower-friction v1 recommendations. |
