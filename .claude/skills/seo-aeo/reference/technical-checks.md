# Technical Checks Reference

## Use when
Use this for cleanup-first technical SEO audits before content or AEO growth recommendations.

## Inputs
- Repo inventory output.
- Framework, route, page, metadata, robots, sitemap, schema, and package-script evidence.
- Rendered URL checks, crawler exports, redirects/status data, or user-provided crawl reports when available.

## Checks
- Crawl and index eligibility: robots rules, meta robots, X-Robots-Tag, canonical target, status code, redirects, blocked assets, and rendered content availability.
- URL signals: canonical consistency, trailing slash policy, duplicate parameters, pagination, faceted URLs, hreflang clusters, and sitemap inclusion.
- Template inventory: static routes, dynamic route generators, metadata emitters, schema emitters, image components, navigation, and content sources.
- Metadata and headings: title, description, H1, duplicate templates, missing fields, intent mismatch, and truncation risk.
- Internal links: orphan risk, hub/supporting pages, breadcrumbs, pagination links, anchor clarity, and canonical conflicts.
- Media and rendering: image dimensions, lazy loading around LCP candidates, preload candidates, script loading, hydration errors, and blocked resources.
- Prioritize fixes that unblock discovery or prevent wrong indexing before snippet, schema, content, or performance optimizations.

## Output fields
- `id`
- `type`
- `severity`
- `impact`
- `effort`
- `confidence`
- `url_or_route`
- `file_refs`
- `evidence`
- `recommended_action`
- `verification`

## Do not
- Do not recommend broad robots, canonical, redirect, or sitemap changes without explicit user approval.
- Do not assume source code output equals rendered HTML for JavaScript-rendered sites.
- Do not prioritize content expansion before crawlability, indexability, canonical, and sitemap blockers are understood.
- Do not collapse separate signals such as robots disallow, noindex, canonicalization, and sitemap omission into one generic indexing issue.
