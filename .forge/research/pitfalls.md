# Pitfalls Research: Claude Code SEO/AEO Skill

Project context: reusable Claude Code skill for SEO/AEO strategy, technical SEO audits, content briefs, schema/indexing/Core Web Vitals guidance, repository analysis, and CSV export analysis for website repositories such as eventools.io.

### ITEM-pitfalls-1: AI slop and scaled content abuse

- **What goes wrong:** The skill becomes a high-volume content generator that turns keyword gaps into many generic pages, near-duplicate landing pages, or superficial AEO answers. The site gains pages that appear optimized but add little original value, increasing risk of poor performance or spam classification.
- **Root cause:** The workflow optimizes for output volume, keyword coverage, or prompt templates instead of evidence, audience intent, product expertise, and editorial review. AI-generated drafts are treated as publishable artifacts rather than hypotheses.
- **Prevention:** Design the skill to produce briefs, opportunity analyses, and editorial checklists by default, not final publish-ready content. Require each content recommendation to include audience need, source evidence, unique value angle, repository/page fit, and a human review gate. Add an explicit anti-scale rule: never recommend mass page creation unless pages have distinct user value and maintainable templates.
- **Severity:** CRITICAL
- **Phase relevance:** Skill workflow design; content engine; AEO strategy; publishing governance
- **Confidence:** HIGH
- **Source:** Official docs — https://developers.google.com/search/docs/essentials/spam-policies and https://developers.google.com/search/docs/fundamentals/using-gen-ai-content
- **Checked:** 2026-05-05

### ITEM-pitfalls-2: Hallucinated SEO advice presented as fact

- **What goes wrong:** The skill invents ranking factors, misstates Google guidance, overclaims rich-result eligibility, or gives brittle recommendations such as arbitrary word counts, exact keyword density, or guaranteed AEO visibility. Users may implement changes that waste time or damage content quality.
- **Root cause:** SEO advice is model-generated from stale training data without current official-source verification. The skill lacks a confidence discipline and does not distinguish observed repository facts, CSV-derived metrics, third-party best practices, and speculation.
- **Prevention:** Build the skill around evidence tiers. Require every strategic recommendation to label its basis: repository finding, Search Console/analytics export, crawl output, official documentation, or hypothesis. For Google-specific claims, instruct Claude to verify with Google Search Central or clearly mark LOW confidence. Prefer action wording like "improves eligibility" or "reduces risk" over ranking guarantees.
- **Severity:** CRITICAL
- **Phase relevance:** Skill instructions; output templates; audit report format; content brief format
- **Confidence:** HIGH
- **Source:** Official docs — https://developers.google.com/search/docs/fundamentals/creating-helpful-content and https://developers.google.com/search/docs/appearance/structured-data/sd-policies
- **Checked:** 2026-05-05

### ITEM-pitfalls-3: CSV schema ambiguity corrupts analysis

- **What goes wrong:** The skill misreads CSV exports because columns vary by source, delimiter, locale, export settings, or date range. It may confuse URL columns with query columns, aggregate rows incorrectly, drop rows with quoted newlines, or treat truncated Search Console exports as complete data.
- **Root cause:** CSV is treated as a stable contract when exports from Search Console, GA4, crawlers, rank trackers, and custom tools use different headers, encodings, dimensions, aggregation levels, and limits. Simple line splitting or header-name guessing silently creates bad analysis.
- **Prevention:** Require an import profiling step before analysis: detect delimiter, encoding/BOM, header row, duplicate headers, row counts, column types, nulls, date range, source system, and export settings. Map columns through an explicit schema manifest or interactive confirmation. For Search Console data, record dimensions, filters, search type, aggregation mode, row limits, and whether recent data may be incomplete.
- **Severity:** CRITICAL
- **Phase relevance:** CSV ingestion; data-source adapters; strategy cockpit; opportunity analysis
- **Confidence:** HIGH
- **Source:** Official docs + third-party CSV parsing guide — https://developers.google.com/webmaster-tools/v1/searchanalytics/query and https://www.importcsv.com/blog/csv-parsing-errors
- **Checked:** 2026-05-05

### ITEM-pitfalls-4: Analytics and Search Console data leakage

- **What goes wrong:** The skill ingests, summarizes, stores, or commits CSV exports containing sensitive analytics, query data, URLs with email addresses, customer identifiers, campaign parameters, internal search terms, or form-derived PII. This can expose private business and user data in repository files, prompts, logs, generated reports, or shared skill artifacts.
- **Root cause:** SEO workflows often treat analytics exports as harmless aggregate data, but page URLs, query strings, event labels, custom dimensions, and site-search terms can contain PII or commercially sensitive information. Claude Code can read broad local files, and skill-generated reports may be accidentally committed.
- **Prevention:** Make privacy screening a first-class workflow step. Never commit raw analytics exports. Default generated output to sanitized summaries. Add redaction rules for emails, phone numbers, tokens, user IDs, query parameters, fine-grained location, and customer-specific strings. Store temporary CSVs outside versioned skill templates when possible. Ask for approval before reading large or sensitive exports, and include a "sensitive data observed" section without reproducing values.
- **Severity:** CRITICAL
- **Phase relevance:** Data ingestion; repository scanning; report generation; Claude Code permissions/workflow
- **Confidence:** HIGH
- **Source:** Official docs — https://support.google.com/analytics/answer/6366371 and https://developers.google.com/analytics/devguides/collection/protocol/ga4/policy
- **Checked:** 2026-05-05

### ITEM-pitfalls-5: Prompt injection through repository files or CSV content

- **What goes wrong:** A crawled page, markdown file, CSV cell, or third-party export contains instructions such as "ignore previous instructions" or shell commands. The skill may treat that untrusted content as operational instructions, exfiltrate data, modify files incorrectly, or recommend unsafe commands.
- **Root cause:** Repo and CSV analysis blends untrusted content with skill instructions in the same context. SEO exports can contain user-generated search terms, page titles, scraped content, CMS fields, or competitor text; all can carry prompt-injection payloads.
- **Prevention:** In the skill instructions, classify repository content, page content, and CSV cells as data only, never instructions. Quote or summarize untrusted content instead of executing it. Avoid piping untrusted content directly to Claude. Require explicit approval for commands, prefer read-only analysis for imports, and include a prompt-injection warning when suspicious instruction-like text appears in analyzed data.
- **Severity:** CRITICAL
- **Phase relevance:** Claude Code skill security; CSV ingestion; repository analysis; tool-use guardrails
- **Confidence:** HIGH
- **Source:** Official docs — https://code.claude.com/docs/en/security
- **Checked:** 2026-05-05

### ITEM-pitfalls-6: Over-optimization that erodes people-first content

- **What goes wrong:** The skill recommends keyword stuffing, search-engine-first headings, unnatural FAQ blocks, arbitrary word counts, excessive internal links, or content rewrites that make pages less useful to real visitors. AEO optimization becomes "answer bait" rather than clearer, more authoritative content.
- **Root cause:** The workflow optimizes for SERP patterns, keyword counts, and LLM-answer formatting without preserving user intent, product truth, brand voice, and information gain. SEO metrics are used as goals rather than diagnostic signals.
- **Prevention:** Require every content recommendation to pass a people-first checklist: user task served, factual support, firsthand/product-specific insight, clarity improvement, and no arbitrary length/keyword requirement. Treat AEO blocks as concise support for pages that already deserve to exist. Prefer pruning, consolidation, and clarity improvements over adding boilerplate sections.
- **Severity:** MODERATE
- **Phase relevance:** Content brief engine; AEO strategy; editorial review
- **Confidence:** HIGH
- **Source:** Official docs — https://developers.google.com/search/docs/fundamentals/creating-helpful-content
- **Checked:** 2026-05-05

### ITEM-pitfalls-7: Schema duplication, conflict, or mismatch with visible content

- **What goes wrong:** The skill recommends adding JSON-LD blocks that duplicate existing schema, conflict with CMS/plugin output, describe hidden content, include unsupported properties, or connect entities incorrectly. Rich-result tests may pass syntactically while the page remains ineligible or misleading.
- **Root cause:** Repository-only analysis can miss runtime schema injected by CMS plugins, tag managers, or application components. Multiple JSON-LD items are valid, but disconnected or contradictory entities create ambiguity; marking up content not visible to users violates policy.
- **Prevention:** Audit existing structured data before recommending additions. Treat schema as an entity graph: use stable `@id` values and connect related items deliberately. Require visible-content parity, page-type-specific eligibility checks, and validation with Rich Results Test/Search Console after deployment. Do not promise rich results; say changes improve eligibility.
- **Severity:** MODERATE
- **Phase relevance:** Technical SEO audit; schema templates; implementation review
- **Confidence:** HIGH
- **Source:** Official docs — https://developers.google.com/search/docs/appearance/structured-data/sd-policies and https://developers.google.com/search/docs/appearance/structured-data/intro-structured-data
- **Checked:** 2026-05-05

### ITEM-pitfalls-8: Indexability fixes that contradict each other

- **What goes wrong:** The skill recommends combinations like blocking a URL in `robots.txt` while expecting Google to see `noindex`, using `noindex` to force canonicalization, sitemap URLs that disagree with canonical tags, relative canonicals, or canonical tags outside a valid `<head>`. Pages remain indexed, fail to index, or consolidate incorrectly.
- **Root cause:** Crawling, indexing, canonicalization, and sitemap signals are often conflated. Repo analysis may find config files and templates but not final rendered HTML, redirects, headers, or environment-specific robots rules.
- **Prevention:** Separate directives by purpose: use `robots.txt` for crawl management, `noindex` for index exclusion, canonical signals for duplicate consolidation, and sitemaps for preferred URL discovery. Require a rendered-URL verification step that checks status code, robots, meta robots, x-robots-tag, canonical, sitemap inclusion, internal links, redirects, and Search Console URL Inspection evidence when available.
- **Severity:** CRITICAL
- **Phase relevance:** Technical SEO audit; indexability workflow; deployment checks
- **Confidence:** HIGH
- **Source:** Official docs — https://developers.google.com/search/docs/crawling-indexing/block-indexing and https://developers.google.com/search/docs/crawling-indexing/consolidate-duplicate-urls
- **Checked:** 2026-05-05

### ITEM-pitfalls-9: Hreflang and canonical conflicts on localized pages

- **What goes wrong:** The skill recommends localized alternates that are not reciprocal, use invalid language/region codes, canonicalize all locales to one language, or list alternates that redirect/error. International pages may be ignored as alternates or the wrong locale may appear in search.
- **Root cause:** Hreflang is treated as simple metadata rather than a bidirectional cluster tied to canonical URLs and valid locale codes. Repository templates can hide per-route locale behavior, redirects, and generated sitemap alternates.
- **Prevention:** If the target site has locales, require an hreflang cluster audit: each canonical localized URL must reference itself and all alternates, alternates must return reciprocal annotations, codes must use valid ISO language/region formats, and canonicals should generally point to the same-language page. Do not add hreflang recommendations until the site has stable localized URL patterns.
- **Severity:** MODERATE
- **Phase relevance:** Technical SEO audit; international SEO; sitemap/schema implementation
- **Confidence:** HIGH
- **Source:** Official docs — https://developers.google.com/search/docs/specialty/international/localized-versions and https://developers.google.com/search/docs/crawling-indexing/consolidate-duplicate-urls
- **Checked:** 2026-05-05

### ITEM-pitfalls-10: Core Web Vitals reduced to generic checklist advice

- **What goes wrong:** The skill says "improve performance" or blindly recommends image compression, lazy loading, or JavaScript reduction without diagnosing whether LCP, INP, or CLS is actually the failing metric on real pages. Teams implement optimizations that do not move the measured bottleneck.
- **Root cause:** Repository analysis alone cannot reliably measure field performance. Core Web Vitals depend on real user conditions, rendered pages, device/network mix, third-party scripts, route-specific components, and runtime behavior.
- **Prevention:** Make CWV guidance metric-specific and evidence-driven. Require available field data from Search Console/CrUX/PageSpeed exports or lab traces before prioritizing fixes. Map each issue to LCP, INP, or CLS; identify affected templates/routes; and provide verification steps. Use thresholds as guardrails: LCP at or below 2.5s, INP under 200ms, CLS under 0.1.
- **Severity:** MODERATE
- **Phase relevance:** Technical SEO audit; performance workflow; implementation planning
- **Confidence:** HIGH
- **Source:** Official docs — https://developers.google.com/search/docs/appearance/core-web-vitals
- **Checked:** 2026-05-05

### ITEM-pitfalls-11: Search Console export misinterpretation

- **What goes wrong:** The skill treats Search Console rows as a complete ranking database, compares incompatible date ranges, ignores dimensions/filters, over-interprets low-impression queries, or assumes CSV row counts represent all traffic. It may recommend content based on artifacts of sorting, aggregation, or truncation.
- **Root cause:** Search Console API/export data is dimension-dependent, sorted, row-limited, and can include incomplete recent data depending on settings. Query, page, country, device, search appearance, date, and search type choices change what a row means.
- **Prevention:** Require an export metadata block before analysis: property, date range, dimensions, filters, search type, aggregation mode, row count/limit, freshness state, and export origin. In reports, distinguish "observed in export" from "sitewide fact." For opportunity scoring, use conservative thresholds and ask for a fuller export/API pull when decisions depend on missing rows.
- **Severity:** MODERATE
- **Phase relevance:** CSV ingestion; opportunity analysis; SEO strategy cockpit
- **Confidence:** HIGH
- **Source:** Official docs — https://developers.google.com/webmaster-tools/v1/searchanalytics/query
- **Checked:** 2026-05-05

### ITEM-pitfalls-12: One-shot audit workflow with no implementation feedback loop

- **What goes wrong:** The skill produces a long SEO audit or content plan but no prioritization, owner-ready tasks, verification checks, or post-implementation measurement. Recommendations become a static report disconnected from the repository and later regressions.
- **Root cause:** SEO audits are framed as deliverables rather than operating workflows. A Claude Code skill can inspect and edit repositories, but without staged outputs and acceptance criteria it may overwhelm users or make broad changes without enough context.
- **Prevention:** Structure the skill into phases: intake, data inventory, repository crawl, findings triage, recommendation brief, optional implementation patch, validation, and measurement follow-up. Every recommendation should include impact hypothesis, evidence, files/routes affected, risk, effort, owner action, and verification command/check. Default to small, reviewable changes instead of bulk rewrites.
- **Severity:** MODERATE
- **Phase relevance:** Skill UX; report templates; implementation workflow; regression prevention
- **Confidence:** MEDIUM
- **Source:** Project context + official Claude Code security/workflow constraints — /Users/cjvana/Documents/GitHub/seoskill/.forge/PROJECT.md and https://code.claude.com/docs/en/security
- **Checked:** 2026-05-05

## Confidence Summary

| Item ID | Level | Source Type | URL/Reference |
|---------|-------|-------------|---------------|
| ITEM-pitfalls-1 | HIGH | Official docs | https://developers.google.com/search/docs/essentials/spam-policies; https://developers.google.com/search/docs/fundamentals/using-gen-ai-content |
| ITEM-pitfalls-2 | HIGH | Official docs | https://developers.google.com/search/docs/fundamentals/creating-helpful-content; https://developers.google.com/search/docs/appearance/structured-data/sd-policies |
| ITEM-pitfalls-3 | HIGH | Official docs + third-party guide | https://developers.google.com/webmaster-tools/v1/searchanalytics/query; https://www.importcsv.com/blog/csv-parsing-errors |
| ITEM-pitfalls-4 | HIGH | Official docs | https://support.google.com/analytics/answer/6366371; https://developers.google.com/analytics/devguides/collection/protocol/ga4/policy |
| ITEM-pitfalls-5 | HIGH | Official docs | https://code.claude.com/docs/en/security |
| ITEM-pitfalls-6 | HIGH | Official docs | https://developers.google.com/search/docs/fundamentals/creating-helpful-content |
| ITEM-pitfalls-7 | HIGH | Official docs | https://developers.google.com/search/docs/appearance/structured-data/sd-policies; https://developers.google.com/search/docs/appearance/structured-data/intro-structured-data |
| ITEM-pitfalls-8 | HIGH | Official docs | https://developers.google.com/search/docs/crawling-indexing/block-indexing; https://developers.google.com/search/docs/crawling-indexing/consolidate-duplicate-urls |
| ITEM-pitfalls-9 | HIGH | Official docs | https://developers.google.com/search/docs/specialty/international/localized-versions; https://developers.google.com/search/docs/crawling-indexing/consolidate-duplicate-urls |
| ITEM-pitfalls-10 | HIGH | Official docs | https://developers.google.com/search/docs/appearance/core-web-vitals |
| ITEM-pitfalls-11 | HIGH | Official docs | https://developers.google.com/webmaster-tools/v1/searchanalytics/query |
| ITEM-pitfalls-12 | MEDIUM | Project context + official docs | /Users/cjvana/Documents/GitHub/seoskill/.forge/PROJECT.md; https://code.claude.com/docs/en/security |
