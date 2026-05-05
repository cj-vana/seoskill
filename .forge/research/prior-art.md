# Prior Art Research: Claude Code SEO/AEO Skill

Project: reusable Claude Code skill for repo-centered SEO/AEO strategy, technical SEO audits, content briefs, schema/indexing/CWV guidance, and CSV export analysis.

Checked date: 2026-05-05.

### ITEM-prior-art-1: Claude Code skills official conventions

- **URL:** https://code.claude.com/docs/en/skills
- **What it does well:** Defines the delivery substrate for this project: a skill directory with required `SKILL.md`, optional supporting files/templates/scripts, YAML frontmatter, direct invocation via `/skill-name`, automatic invocation by description, project/personal install locations, dynamic context injection, arguments, and optional tool pre-approval.
- **What it lacks:** It does not provide SEO-specific workflow structure, data schemas, CSV handling patterns, or audit/report templates.
- **What we can learn:** Build this as `.claude/skills/<skill-name>/SKILL.md` plus referenced supporting files. Keep `SKILL.md` concise and navigational, move detailed checklists/templates/scripts into sibling files, and include a strong `description`/`when_to_use` so Claude invokes it for SEO audits, AEO analysis, content briefs, and CSV review. Prefer project skill during development, then install as a personal skill for use inside `eventools.io`.
- **License:** N/A
- **Confidence:** HIGH
- **Source:** Official docs via WebFetch — https://code.claude.com/docs/en/skills
- **Checked:** 2026-05-05

### ITEM-prior-art-2: Screaming Frog SEO Spider

- **URL:** https://www.screamingfrog.co.uk/seo-spider/
- **What it does well:** Mature desktop technical SEO crawler. It audits broken links, redirects, titles, descriptions, headings, canonicals, directives, hreflang, robots.txt, pagination, duplicate/thin content, internal/external links, crawl depth, images, security, accessibility, structured data, spelling/grammar, rendered JavaScript pages, custom extraction, scheduled crawls, crawl comparison, staging-vs-production checks, and many exports/integrations.
- **What it lacks:** It is not repo-native and does not directly map findings to source files, framework routes, code owners, or Claude Code remediation steps. Full functionality is paid, and the free tier is capped at 500 URLs per crawl.
- **What we can learn:** Use Screaming Frog as the benchmark for audit coverage, but not as the implementation model. The skill should produce prioritized issue groups, affected URLs/files, why-it-matters explanations, fix instructions, exportable CSV/JSON/Markdown, and crawl-diff workflows for PR/staging comparisons.
- **License:** Proprietary commercial; free limited tier, paid annual licence
- **Confidence:** HIGH
- **Source:** Product docs via WebFetch — https://www.screamingfrog.co.uk/seo-spider/
- **Checked:** 2026-05-05

### ITEM-prior-art-3: Sitebulb

- **URL:** https://sitebulb.com/product/
- **What it does well:** Strong technical SEO audit product with desktop/cloud offerings, rich crawl reports, prioritized explanations, audit comparison, JavaScript crawling, automation, collaboration, structured data checks, accessibility, links, duplicate content, content quality, search traffic, and visual reporting.
- **What it lacks:** It is commercial and external to the repo workflow. It diagnoses websites but does not inherently create source-level patches, route-aware findings, Claude prompts, or skill-local templates.
- **What we can learn:** The skill should imitate Sitebulb’s explanatory prioritization: each finding should say severity, evidence, cause, affected assets, and recommended fix. Avoid dumping raw audit facts without ordering or teaching the user what to do next.
- **License:** Proprietary commercial SaaS/desktop product
- **Confidence:** HIGH
- **Source:** Product docs via WebFetch — https://sitebulb.com/product/
- **Checked:** 2026-05-05

### ITEM-prior-art-4: Unlighthouse

- **URL:** https://unlighthouse.dev/
- **What it does well:** Open-source “Lighthouse for your entire site” workflow. It discovers URLs from sitemaps, robots files, and links; runs concurrent Lighthouse audits; uses smart sampling to avoid excessive duplicate/dynamic route work; and produces a searchable report UI. GitHub release data found v0.17.9 on 2026-04-15, Node >=20 in the project README, and MIT licensing.
- **What it lacks:** It focuses on Lighthouse-style technical/performance/a11y/SEO signals, not keyword strategy, GSC/Ahrefs interpretation, content briefs, schema eligibility nuance, or repo source mapping.
- **What we can learn:** For technical/CWV workflows, do not invent a Lighthouse crawler if Unlighthouse is available. The skill should guide Claude to run or recommend Unlighthouse for site-wide Lighthouse evidence, then translate report output into prioritized repo tasks and content/technical recommendations.
- **License:** MIT
- **Confidence:** HIGH
- **Source:** Official site and GitHub via WebFetch — https://unlighthouse.dev/ and https://github.com/harlan-zw/unlighthouse
- **Checked:** 2026-05-05

### ITEM-prior-art-5: Google Lighthouse

- **URL:** https://github.com/GoogleChrome/lighthouse
- **What it does well:** Official open-source auditing engine for performance, accessibility, best practices, and SEO. It supports CLI and Node usage, categories such as `seo` and `performance`, custom configs, throttling, headers, and HTML/JSON/CSV outputs. Current GitHub docs indicate Node 22 LTS or newer.
- **What it lacks:** It audits individual pages and web app quality signals; it is not a full SEO strategy, keyword, backlink, SERP, content brief, or ranking tool. Single runs can vary and should not be treated as absolute truth.
- **What we can learn:** Use Lighthouse as an evidence source for technical SEO/CWV/a11y/best-practice recommendations. The skill should clearly separate Lighthouse evidence from search demand, content opportunity, backlink, and AEO strategy analysis.
- **License:** Apache-2.0
- **Confidence:** HIGH
- **Source:** GitHub via WebFetch — https://github.com/GoogleChrome/lighthouse
- **Checked:** 2026-05-05

### ITEM-prior-art-6: LibreCrawl

- **URL:** https://github.com/PhialsBasement/LibreCrawl
- **What it does well:** Open-source web-based SEO crawler positioned as a free Screaming Frog alternative. It supports multi-user crawling, title/meta/heading extraction, issue detection, internal/external link analysis, JavaScript rendering via Playwright Chromium, PageSpeed/Core Web Vitals integration, plugin tabs, local mode, and CSV/JSON/XML exports.
- **What it lacks:** It is a standalone web app, not a Claude Code skill. Maturity, maintenance, and audit depth need project-specific verification before relying on it in a production workflow.
- **What we can learn:** Its export formats and Playwright-rendered crawling are useful patterns. The skill should accept crawl exports from tools like LibreCrawl and, if supporting code is added, prefer simple CSV/JSON parsers over building a full UI crawler.
- **License:** MIT
- **Confidence:** MEDIUM
- **Source:** GitHub via WebFetch — https://github.com/PhialsBasement/LibreCrawl
- **Checked:** 2026-05-05

### ITEM-prior-art-7: SiteOne Crawler

- **URL:** https://github.com/janreges/siteone-crawler
- **What it does well:** Open-source Rust crawler/analyzer for SEO, security, accessibility, performance, caching, SSL/TLS, best practices, local/dev URLs, sitemaps, offline cloning, Markdown conversion, JSON/HTML/text reports, CI quality gates, robots.txt handling, URL filtering, and sitemap generation.
- **What it lacks:** It is a crawler/reporting tool rather than a strategist or brief engine. It will not know brand positioning, keyword priorities, conversion goals, or repository intent unless Claude layers that analysis on top.
- **What we can learn:** Use it as prior art for a developer-native technical audit workflow: crawl local/staging sites, export structured JSON/Markdown, and optionally fail CI on high-severity SEO/site-quality regressions. Its Markdown export is especially relevant for AI-readable site snapshots.
- **License:** MIT
- **Confidence:** HIGH
- **Source:** GitHub via WebFetch — https://github.com/janreges/siteone-crawler
- **Checked:** 2026-05-05

### ITEM-prior-art-8: MCP-SEO

- **URL:** https://github.com/g-battaglia/mcp-seo
- **What it does well:** AI-agent-oriented SEO toolkit exposed as a Python CLI and MCP server. It includes rendering, fetches, meta/headings/links/images/content/headers/sitemap/robots/structured-data/performance/mobile/URL/accessibility analyzers, screenshots, OG image generation, site crawling, duplicate detection, Lighthouse-like scoring, structured outputs, and Markdown reports.
- **What it lacks:** License signals were inconsistent in fetched content: README mentioned AGPL v3 while GitHub sidebar/navigation indicated MIT. It is also an MCP/toolkit dependency, not the skill itself.
- **What we can learn:** The skill should adopt its intent-based workflow separation: quick audit, full audit, technical audit, competitive review, focused analyzers before full crawls, structured JSON-style evidence, and Markdown executive summaries. Verify license before reusing code; concept reuse is safer than code reuse.
- **License:** Unclear from fetched content: conflicting AGPL v3/MIT signals
- **Confidence:** MEDIUM
- **Source:** GitHub via WebFetch — https://github.com/g-battaglia/mcp-seo
- **Checked:** 2026-05-05

### ITEM-prior-art-9: seofor.dev

- **URL:** https://seofor.dev/
- **What it does well:** Open-source terminal tool for auditing localhost development servers for SEO issues. It crawls local sites, uses Playwright for JavaScript rendering, checks titles/meta/headings/images/links, exports AI-ready prompts for Claude/Cursor/ChatGPT, supports IndexNow submission, and targets common frameworks such as Next.js, Django, Rails, Laravel, and Astro.
- **What it lacks:** It appears focused on local technical checks and AI prompts, not broad SEO/AEO strategy, GSC/Ahrefs CSV analysis, schema validation triage, or content opportunity briefs.
- **What we can learn:** This is the closest conceptual prior art for repo-centered SEO. The skill should treat the repository plus local server as first-class inputs and generate AI-actionable remediation, not only audit reports. If adding helper scripts, design them around local URLs and framework routes.
- **License:** Open source indicated by search/GitHub result; exact license not verified from fetched page
- **Confidence:** MEDIUM
- **Source:** Official site via WebFetch — https://seofor.dev/
- **Checked:** 2026-05-05

### ITEM-prior-art-10: Content Harmony content briefs

- **URL:** https://www.contentharmony.com/product/content-briefs/
- **What it does well:** Provides a structured content workflow from keyword report to customizable brief to content grading. Briefs can include sections for overview, SEO/content requirements, outline, keywords/topics, reader questions, links/resources, audience, brand point of view, CTA, visuals, comments, notes, and instructions. Research data such as questions, related searches, and topic-model phrases can be inserted into briefs.
- **What it lacks:** It is a commercial SaaS and not repo-aware. It does not directly inspect website source code, route structure, existing internal links, schema files, or deployed/static build artifacts.
- **What we can learn:** The skill’s content brief engine should use a repeatable but customizable template. Separate research evidence from writer instructions, include internal link targets from the repo/site, define search intent and answer format, and output copy-friendly Markdown suitable for Docs/Notion/CMS use.
- **License:** Proprietary commercial SaaS
- **Confidence:** HIGH
- **Source:** Product docs via WebFetch — https://www.contentharmony.com/product/content-briefs/
- **Checked:** 2026-05-05

### ITEM-prior-art-11: Frase

- **URL:** https://www.frase.io/
- **What it does well:** Commercial SEO/content platform that turns target queries into competitor analysis, gap discovery, SEO briefs, outlines, topic targets, draft optimization, content scoring, and GEO/AI-citation-readiness signals. It also emphasizes brand voice, governance, clusters, programmatic SEO, and visibility across Google/AI platforms.
- **What it lacks:** It is proprietary and can encourage generic content generation if copied blindly. It is not designed to operate from a website repository as the source of truth.
- **What we can learn:** Use the workflow shape, not the content-generator behavior: keyword/query → SERP/context scan → competitor gaps → intent → outline → answer-ready sections → evidence/citations → human review. The skill should explicitly avoid producing undifferentiated AI articles and instead produce strategic briefs and repo-aware recommendations.
- **License:** Proprietary commercial SaaS
- **Confidence:** HIGH
- **Source:** Product site via WebFetch — https://www.frase.io/
- **Checked:** 2026-05-05

### ITEM-prior-art-12: llms.txt proposal

- **URL:** https://llmstxt.org/
- **What it does well:** Proposes a simple Markdown file at `/llms.txt` that curates a website’s most important LLM-readable context and links. It recommends H1 title, optional summary blockquote, explanatory text, H2 sections, Markdown links with notes, and an optional section for lower-priority resources. It also proposes `.md` URL variants for LLM-readable pages.
- **What it lacks:** It is an emerging community proposal, not an official search-engine ranking standard. Fetched official Google/OpenAI/Anthropic materials did not present `llms.txt` as required for AI search inclusion.
- **What we can learn:** The skill should include `llms.txt` as an optional AEO artifact, not a magic ranking lever. Recommend it only when the site has durable docs/resources worth curating, and pair it with robots.txt, sitemap, crawlability, canonical content, strong page text, and source citations.
- **License:** N/A
- **Confidence:** HIGH
- **Source:** Primary proposal via WebFetch — https://llmstxt.org/
- **Checked:** 2026-05-05

### ITEM-prior-art-13: Google AI features guidance

- **URL:** https://developers.google.com/search/docs/appearance/ai-features
- **What it does well:** Officially clarifies that Google AI Overviews/AI Mode use the same SEO foundations as regular Search. Google says there are no additional AI-specific requirements, no required machine-readable AI files, and no special schema.org markup needed. Eligibility depends on being indexed and eligible for Search snippets. Recommended fundamentals include crawlability, internal links, page experience, text availability, helpful media, accurate structured data, current Merchant Center/Business Profile data, and Search Console verification.
- **What it lacks:** It does not provide a content brief workflow, repo audit method, or detailed implementation guidance for specific frameworks.
- **What we can learn:** The skill should be conservative about AEO claims. It should prioritize crawlability, indexability, useful content, structured visible text, snippet controls, and evidence quality before experimental artifacts. Avoid promising AI Overview inclusion from `llms.txt`, schema, or prompt-styled content.
- **License:** N/A
- **Confidence:** HIGH
- **Source:** Official docs via WebFetch — https://developers.google.com/search/docs/appearance/ai-features
- **Checked:** 2026-05-05

### ITEM-prior-art-14: AI crawler controls from OpenAI and Anthropic

- **URL:** https://developers.openai.com/api/docs/bots and https://support.claude.com/en/articles/8896518-does-anthropic-crawl-data-from-the-web-and-how-can-site-owners-block-the-crawler
- **What it does well:** OpenAI documents distinct user agents for search visibility (`OAI-SearchBot`), training (`GPTBot`), user-triggered browsing/actions (`ChatGPT-User`), and ad landing-page review (`OAI-AdsBot`). Anthropic documents `ClaudeBot`, `Claude-User`, and `Claude-SearchBot`, with robots.txt controls and rate guidance. Both emphasize crawler/user-agent controls rather than `llms.txt`.
- **What it lacks:** Neither fetched official source said that allowing these crawlers guarantees AI citations or answer visibility. `ChatGPT-User`/user-triggered access may behave differently from standard crawling controls.
- **What we can learn:** The AEO audit should inspect `robots.txt` for Google, OpenAI, Anthropic, and other relevant bot access separately for search/indexing vs training preferences. The skill should ask the user’s policy preference before recommending broad AI crawler allowance.
- **License:** N/A
- **Confidence:** HIGH
- **Source:** Official docs via WebFetch — https://developers.openai.com/api/docs/bots; https://support.claude.com/en/articles/8896518-does-anthropic-crawl-data-from-the-web-and-how-can-site-owners-block-the-crawler
- **Checked:** 2026-05-05

### ITEM-prior-art-15: Schema.org Validator and Google Rich Results Test

- **URL:** https://validator.schema.org/ and https://search.google.com/test/rich-results
- **What it does well:** Schema.org Validator checks generic Schema.org structured data from URLs or pasted markup and supports JSON-LD, RDFa, and Microdata. Google Rich Results Test checks whether page markup can generate Google rich result formats and should be used first when the goal is Google Search rich-result eligibility.
- **What it lacks:** Schema.org validation is not proof of Google rich-result eligibility. Google Rich Results Test is primarily a web UI; fetched content did not expose batch/API/export automation. Both validators test markup validity/eligibility, not whether structured data matches business truth or user-visible content quality.
- **What we can learn:** The skill should separate two checks: generic schema validity and Google rich-result eligibility. It should also inspect source/repo schema generation, confirm markup matches visible page content, and flag validator results as evidence rather than final strategy.
- **License:** N/A
- **Confidence:** HIGH
- **Source:** Official docs/tools via WebFetch — https://schema.org/docs/validator.html; https://developers.google.com/search/docs/appearance/structured-data; https://search.google.com/test/rich-results
- **Checked:** 2026-05-05

### ITEM-prior-art-16: Google Search Console bulk data export and CSV workflows

- **URL:** https://support.google.com/webmasters/answer/12918484
- **What it does well:** Official Search Console bulk data export sends daily performance data to BigQuery for scalable analysis. It is designed for large sites and repeatable workflows that exceed manual UI exports. BigQuery data can then be queried and exported downstream to CSV/JSON or other destinations.
- **What it lacks:** It excludes anonymized queries and requires BigQuery setup/IAM. Manual Search Console CSV exports and BigQuery exports have different schemas and limits, so the skill cannot assume one universal GSC CSV format.
- **What we can learn:** The skill should support two modes: manual CSV ingestion for small/ad hoc analyses and BigQuery-derived exports for larger/repeatable analyses. Require the user to identify source, date range, dimensions, and filters; then normalize columns before opportunity analysis.
- **License:** N/A
- **Confidence:** HIGH
- **Source:** Official docs/blog via WebFetch — https://support.google.com/webmasters/answer/12918484; https://developers.google.com/search/blog/2023/02/bulk-data-export
- **Checked:** 2026-05-05

### ITEM-prior-art-17: Ahrefs API v3 and manual report exports

- **URL:** https://docs.ahrefs.com/docs/api/reference%2Fintroduction
- **What it does well:** Ahrefs API v3 covers Site Explorer, Keywords Explorer, backlinks, Rank Tracker, Site Audit, SERP Overview, batch analysis, Brand Radar, and subscription usage. Manual reports can be exported from report/table UI controls, with CSV and Google Sheets options in some contexts. Backlinks API supports formats including JSON, CSV, XML, and PHP according to search-result documentation.
- **What it lacks:** API access requires eligible paid plans and API keys; units, row quotas, and rate limits apply. Manual CSV exports can be truncated by subscription-dependent row limits and may vary by report type.
- **What we can learn:** The skill should first accept manual Ahrefs CSV exports rather than require API integration. If API support is later added, design it as optional and credential-aware. Always ask for report type, export date, selected country/database, row cap, and filters before making strategic conclusions.
- **License:** Proprietary commercial API/product
- **Confidence:** HIGH
- **Source:** Official docs/help via WebFetch — https://docs.ahrefs.com/docs/api/reference%2Fintroduction; https://help.ahrefs.com/en/articles/4934988-how-can-we-export-an-ahrefs-report
- **Checked:** 2026-05-05

## Confidence Summary

| Item ID | Level | Source Type | URL/Reference |
|---------|-------|-------------|---------------|
| ITEM-prior-art-1 | HIGH | Official docs | https://code.claude.com/docs/en/skills |
| ITEM-prior-art-2 | HIGH | Product docs | https://www.screamingfrog.co.uk/seo-spider/ |
| ITEM-prior-art-3 | HIGH | Product docs | https://sitebulb.com/product/ |
| ITEM-prior-art-4 | HIGH | Official site/GitHub | https://unlighthouse.dev/; https://github.com/harlan-zw/unlighthouse |
| ITEM-prior-art-5 | HIGH | GitHub | https://github.com/GoogleChrome/lighthouse |
| ITEM-prior-art-6 | MEDIUM | GitHub | https://github.com/PhialsBasement/LibreCrawl |
| ITEM-prior-art-7 | HIGH | GitHub | https://github.com/janreges/siteone-crawler |
| ITEM-prior-art-8 | MEDIUM | GitHub | https://github.com/g-battaglia/mcp-seo |
| ITEM-prior-art-9 | MEDIUM | Official site | https://seofor.dev/ |
| ITEM-prior-art-10 | HIGH | Product docs | https://www.contentharmony.com/product/content-briefs/ |
| ITEM-prior-art-11 | HIGH | Product site | https://www.frase.io/ |
| ITEM-prior-art-12 | HIGH | Primary proposal | https://llmstxt.org/ |
| ITEM-prior-art-13 | HIGH | Official docs | https://developers.google.com/search/docs/appearance/ai-features |
| ITEM-prior-art-14 | HIGH | Official docs | https://developers.openai.com/api/docs/bots; https://support.claude.com/en/articles/8896518-does-anthropic-crawl-data-from-the-web-and-how-can-site-owners-block-the-crawler |
| ITEM-prior-art-15 | HIGH | Official tools/docs | https://validator.schema.org/; https://search.google.com/test/rich-results |
| ITEM-prior-art-16 | HIGH | Official docs/blog | https://support.google.com/webmasters/answer/12918484; https://developers.google.com/search/blog/2023/02/bulk-data-export |
| ITEM-prior-art-17 | HIGH | Official docs/help | https://docs.ahrefs.com/docs/api/reference%2Fintroduction; https://help.ahrefs.com/en/articles/4934988-how-can-we-export-an-ahrefs-report |
