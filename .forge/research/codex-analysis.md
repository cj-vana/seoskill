OpenAI Codex v0.124.0 (research preview)
--------
session id: 019df91d-69bf-75b2-a4df-79e3288bf4e7
--------
user
Read .forge/PROJECT.md. Then write a concise research analysis to stdout. Do NOT review any code or plan. Do NOT search the web — analyze based on your training knowledge.

Cover these sections with specific, opinionated recommendations:
1. EXISTING SOLUTIONS — what open-source and commercial products exist in this space
2. RECOMMENDED STACK — specific libraries with versions, and what to avoid
3. ARCHITECTURE — how to structure the system, component boundaries, data flow
4. PITFALLS — domain-specific mistakes and how to prevent them
5. QUESTIONS — what you would ask before building this

Output ONLY your analysis text. No tool call logs, no search results, just the analysis.
2026-05-05T17:09:08.289061Z ERROR rmcp::transport::worker: worker quit with fatal: Transport channel closed, when Auth(TokenRefreshFailed("Failed to parse server response"))
 succeeded in 0ms:
# Forge Project

## Description
Build a reusable Claude Code skill for SEO/AEO strategy and technical SEO workflows, inspired by the Agensi post but not implemented as a generic content generator. The skill should help Claude act as an SEO strategist, AEO/content opportunity analyst, technical SEO auditor, and content brief engine when working in a website repository such as eventools.io.

The user wants this created in the current `/Users/cjvana/Documents/GitHub/seoskill` workspace as a Claude skill that can later be used while working in the eventools.io repo. It should support repository analysis plus CSV exports when available, but the exact workflow is intentionally open and should be shaped through questions.

## Constraints
- Deliverable should be a Claude Code skill, not a standalone SaaS product.
- Hybrid deliverable: skill documentation/workflow plus any supporting code/templates needed for practical use.
- Should cover all core areas if feasible: SEO audit, AEO strategy, technical SEO, content engine/briefs, schema/indexing/Core Web Vitals guidance.
- First data-source direction: repository plus CSV exports, with uncertainty about exact source formats.
- Avoid blindly copying the poster's approach; design a more reusable, repo-centered workflow.

## Context
- Greenfield/Brownfield: Greenfield workspace for a reusable skill, intended for use in existing website repos later.
- Platform: Claude Code skill usable from local repositories; target usage includes eventools.io.
- Deliverable type: hybrid
- Date: 2026-05-05

## Intake Q&A

### Where should this Forge run target the eventools.io codebase?
The user initially said they think they want this to be a skill usable while working in the repo, and that the repo is in the GitHub folder.

### What kind of deliverable should this be?
Hybrid.

### What should the first useful version do for eventools.io?
All of the suggested areas if feasible: SEO audit CLI/workflow, content engine, technical SEO, and strategy cockpit.

### Which data sources should the workflow support first?
The user was unsure.

### Which local repo should receive the reusable SEO/AEO Claude skill and Forge artifacts?
After discovering nearby eventools directories, the user chose to stay in the current `seoskill` workspace.

### What shape should the skill take?
A Claude skill.

### What should the first version assume it has available?
Repository plus CSV exports.

codex
1. EXISTING SOLUTIONS

Open-source: Crawlee/Playwright for crawling rendered sites, Scrapy for large crawl pipelines, Lighthouse CI for performance/Core Web Vitals lab checks, pa11y/axe-core for accessibility-adjacent checks, linkinator/linkchecker for broken links, sitemap parsers, extruct/microdata parsers for schema, BeautifulSoup/trafilatura/readability-lxml for content extraction, pandas/duckdb for CSV analysis. These are useful primitives, not finished SEO strategy systems.

Commercial: Screaming Frog SEO Spider, Sitebulb, Lumar/Deepcrawl, Botify, Oncrawl, ContentKing/Conductor Website Monitoring, Ahrefs, Semrush, Moz, seoClarity, BrightEdge, Conductor, Clearscope, MarketMuse, SurferSEO, Frase, AlsoAsked, AnswerThePublic. The best products either crawl/audit, provide keyword/link intelligence, or optimize content briefs. Very few are repo-native, agent-friendly, or designed to turn codebase structure plus CSV exports into implementation-ready SEO/AEO work.

Recommendation: position this skill as a repo-centered SEO/AEO operating system, not a replacement for Ahrefs/Semrush/Screaming Frog. It should ingest their exports when available, inspect the website repo directly, and produce prioritized technical fixes, content opportunities, and implementation briefs.

2. RECOMMENDED STACK

Use Python 3.11+ for scripts because CSV, HTML, sitemap, and report generation are stronger there than in shell-only workflows.

Recommended libraries:
- `pandas==2.2.2` for CSV normalization and joins.
- `duckdb==1.0.0` for larger export analysis without needing a database server.
- `pydantic==2.8.2` for typed input/output models.
- `typer==0.12.3` for a small CLI.
- `rich==13.7.1` for readable terminal output.
- `beautifulsoup4==4.12.3` plus `lxml==5.2.2` for static HTML parsing.
- `extruct==0.16.0` for structured data extraction.
- `PyYAML==6.0.2` for config.
- `jinja2==3.1.4` for content brief/report templates.
- `pytest==8.2.2` for script tests.
- Optional Node sidecar: `@lhci/cli`, `playwright`, and `linkinator` for rendered crawl/performance/link checks.

Avoid building a generic AI content generator, scraping Google SERPs directly, inventing proprietary SEO metrics, or depending on one vendor export schema. Also avoid a monolithic script; the skill should be workflow-first with small reusable utilities.

3. ARCHITECTURE

Structure the skill around clear modes:

- `SKILL.md`: primary Claude-facing workflow, decision tree, prompts, audit checklists, and output contracts.
- `templates/`: markdown templates for technical audit, AEO opportunity map, content brief, schema plan, internal linking plan, migration checklist.
- `schemas/`: Pydantic models or JSON Schemas for normalized pages, queries, keywords, crawl rows, content briefs, and findings.
- `scripts/`: small CLIs for CSV normalization, sitemap parsing, repo URL inventory, metadata extraction, schema extraction, and report assembly.
- `examples/`: sample inputs/outputs using anonymized data.
- `fixtures/`: tiny test CSVs and HTML files.

Data flow should be:

repo scan -> route/page inventory -> metadata/schema/content extraction -> optional CSV import normalization -> entity/topic/query clustering -> issue/opportunity scoring -> human-readable recommendations -> implementation-ready briefs.

Component boundaries:
- Inventory layer: discovers pages, routes, sitemaps, metadata files, redirects, robots, schema, and content locations.
- Import layer: normalizes GSC, GA4, Ahrefs/Semrush, Screaming Frog, and manual keyword CSVs into stable internal tables.
- Analysis layer: identifies technical issues, content gaps, cannibalization, internal-link opportunities, schema opportunities, and AEO answer targets.
- Recommendation layer: ranks by impact, confidence, effort, and evidence.
- Output layer: writes markdown reports and CSVs that Claude can act on inside a target repo.

4. PITFALLS

Do not treat SEO as only content briefs. The highest-value repo-native work is often indexability, templates, metadata rules, structured data, internal linking, sitemap hygiene, canonical handling, pagination, redirects, rendering behavior, and CWV-affecting frontend choices.

Do not assume CSV formats. GSC, GA4, Ahrefs, Semrush, and Screaming Frog exports vary by date, locale, filters, and account setup. Build tolerant column mapping and require provenance notes.

Do not overfit to eventools.io. Use eventools as a target validation repo later, but make the skill generic around concepts: routes, pages, templates, entities, topics, queries, evidence, findings, recommendations.

Do not fabricate keyword volume, rankings, competitors, or SERP features. If exports do not contain the data, mark it unavailable and recommend the next data source.

Do not generate content at scale by default. The better workflow is brief-first: search intent, audience, entity coverage, outline, internal links, schema, source requirements, differentiation, and implementation notes.

Do not ignore AEO differences. Answer engines reward concise factual answer blocks, entity clarity, sourceable claims, schema consistency, topical authority, and retrievable page structure. The skill should recommend answer modules, FAQ/schema only when appropriate, comparison tables, definition blocks, and citation-worthy assets.

5. QUESTIONS

What CSV exports should v1 support first: Google Search Console, GA4, Screaming Frog, Ahrefs, Semrush, or a custom sheet?

What framework does eventools.io use, and where do routes, metadata, sitemap, robots, redirects, and schema live?

Should the skill produce only analysis artifacts, or also edit the target repo when fixes are obvious?

What are the primary business goals: traffic growth, event signups, local/event discovery, lead generation, authority building, or technical cleanup?

Which markets and languages matter first?

Should AEO focus on Google AI Overviews, Perplexity-style answer engines, ChatGPT-style discovery, or general structured answer readiness?

What level of risk is acceptable for automated changes to metadata, schema, redirects, and internal links?

What is the expected output format: markdown reports only, CSV issue queues, Linear/GitHub issues, or implementation briefs per page/topic?
20,184
1. EXISTING SOLUTIONS

Open-source: Crawlee/Playwright for crawling rendered sites, Scrapy for large crawl pipelines, Lighthouse CI for performance/Core Web Vitals lab checks, pa11y/axe-core for accessibility-adjacent checks, linkinator/linkchecker for broken links, sitemap parsers, extruct/microdata parsers for schema, BeautifulSoup/trafilatura/readability-lxml for content extraction, pandas/duckdb for CSV analysis. These are useful primitives, not finished SEO strategy systems.

Commercial: Screaming Frog SEO Spider, Sitebulb, Lumar/Deepcrawl, Botify, Oncrawl, ContentKing/Conductor Website Monitoring, Ahrefs, Semrush, Moz, seoClarity, BrightEdge, Conductor, Clearscope, MarketMuse, SurferSEO, Frase, AlsoAsked, AnswerThePublic. The best products either crawl/audit, provide keyword/link intelligence, or optimize content briefs. Very few are repo-native, agent-friendly, or designed to turn codebase structure plus CSV exports into implementation-ready SEO/AEO work.

Recommendation: position this skill as a repo-centered SEO/AEO operating system, not a replacement for Ahrefs/Semrush/Screaming Frog. It should ingest their exports when available, inspect the website repo directly, and produce prioritized technical fixes, content opportunities, and implementation briefs.

2. RECOMMENDED STACK

Use Python 3.11+ for scripts because CSV, HTML, sitemap, and report generation are stronger there than in shell-only workflows.

Recommended libraries:
- `pandas==2.2.2` for CSV normalization and joins.
- `duckdb==1.0.0` for larger export analysis without needing a database server.
- `pydantic==2.8.2` for typed input/output models.
- `typer==0.12.3` for a small CLI.
- `rich==13.7.1` for readable terminal output.
- `beautifulsoup4==4.12.3` plus `lxml==5.2.2` for static HTML parsing.
- `extruct==0.16.0` for structured data extraction.
- `PyYAML==6.0.2` for config.
- `jinja2==3.1.4` for content brief/report templates.
- `pytest==8.2.2` for script tests.
- Optional Node sidecar: `@lhci/cli`, `playwright`, and `linkinator` for rendered crawl/performance/link checks.

Avoid building a generic AI content generator, scraping Google SERPs directly, inventing proprietary SEO metrics, or depending on one vendor export schema. Also avoid a monolithic script; the skill should be workflow-first with small reusable utilities.

3. ARCHITECTURE

Structure the skill around clear modes:

- `SKILL.md`: primary Claude-facing workflow, decision tree, prompts, audit checklists, and output contracts.
- `templates/`: markdown templates for technical audit, AEO opportunity map, content brief, schema plan, internal linking plan, migration checklist.
- `schemas/`: Pydantic models or JSON Schemas for normalized pages, queries, keywords, crawl rows, content briefs, and findings.
- `scripts/`: small CLIs for CSV normalization, sitemap parsing, repo URL inventory, metadata extraction, schema extraction, and report assembly.
- `examples/`: sample inputs/outputs using anonymized data.
- `fixtures/`: tiny test CSVs and HTML files.

Data flow should be:

repo scan -> route/page inventory -> metadata/schema/content extraction -> optional CSV import normalization -> entity/topic/query clustering -> issue/opportunity scoring -> human-readable recommendations -> implementation-ready briefs.

Component boundaries:
- Inventory layer: discovers pages, routes, sitemaps, metadata files, redirects, robots, schema, and content locations.
- Import layer: normalizes GSC, GA4, Ahrefs/Semrush, Screaming Frog, and manual keyword CSVs into stable internal tables.
- Analysis layer: identifies technical issues, content gaps, cannibalization, internal-link opportunities, schema opportunities, and AEO answer targets.
- Recommendation layer: ranks by impact, confidence, effort, and evidence.
- Output layer: writes markdown reports and CSVs that Claude can act on inside a target repo.

4. PITFALLS

Do not treat SEO as only content briefs. The highest-value repo-native work is often indexability, templates, metadata rules, structured data, internal linking, sitemap hygiene, canonical handling, pagination, redirects, rendering behavior, and CWV-affecting frontend choices.

Do not assume CSV formats. GSC, GA4, Ahrefs, Semrush, and Screaming Frog exports vary by date, locale, filters, and account setup. Build tolerant column mapping and require provenance notes.

Do not overfit to eventools.io. Use eventools as a target validation repo later, but make the skill generic around concepts: routes, pages, templates, entities, topics, queries, evidence, findings, recommendations.

Do not fabricate keyword volume, rankings, competitors, or SERP features. If exports do not contain the data, mark it unavailable and recommend the next data source.

Do not generate content at scale by default. The better workflow is brief-first: search intent, audience, entity coverage, outline, internal links, schema, source requirements, differentiation, and implementation notes.

Do not ignore AEO differences. Answer engines reward concise factual answer blocks, entity clarity, sourceable claims, schema consistency, topical authority, and retrievable page structure. The skill should recommend answer modules, FAQ/schema only when appropriate, comparison tables, definition blocks, and citation-worthy assets.

5. QUESTIONS

What CSV exports should v1 support first: Google Search Console, GA4, Screaming Frog, Ahrefs, Semrush, or a custom sheet?

What framework does eventools.io use, and where do routes, metadata, sitemap, robots, redirects, and schema live?

Should the skill produce only analysis artifacts, or also edit the target repo when fixes are obvious?

What are the primary business goals: traffic growth, event signups, local/event discovery, lead generation, authority building, or technical cleanup?

Which markets and languages matter first?

Should AEO focus on Google AI Overviews, Perplexity-style answer engines, ChatGPT-style discovery, or general structured answer readiness?

What level of risk is acceptable for automated changes to metadata, schema, redirects, and internal links?

What is the expected output format: markdown reports only, CSV issue queues, Linear/GitHub issues, or implementation briefs per page/topic?
