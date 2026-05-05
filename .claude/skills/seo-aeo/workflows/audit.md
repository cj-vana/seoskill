# Audit Workflow

Use this as the default `/seo-aeo` workflow when the user wants a complete SEO/AEO pass.

## Intake

Confirm target path, public domain or staging URL, market/language, business goal, available inputs, artifact permission, raw-value policy, and whether implementation is requested.

## Manifest

Create or propose `.seo-aeo/runs/<id>/manifest.json` with repo, domain, market, business goal, data sources, tools, assumptions, approvals, and unknowns.

## Repo inventory

Inspect framework markers, routes, pages, metadata, robots, sitemap, redirects, schema, content sources, package scripts, and existing SEO tooling. Prefer deterministic helper summaries when available.

## Reference guidance

Use `reference/evidence-model.md`, `reference/technical-checks.md`, `reference/data-sources.md`, `reference/aeo-and-llms.md`, `reference/privacy-and-security.md`, and `reference/content-quality.md` to interpret findings.

## Technical cleanup first

Run the technical workflow before growth recommendations. Prioritize crawlability, indexability, canonical consistency, sitemap/robots alignment, redirects, metadata, schema, internal links, media, and Core Web Vitals evidence.

## CSV and external evidence

Profile GSC, GA4, crawler, Ahrefs, Semrush, or generic CSVs before analysis. Do not interpret columns until the source and metrics are identified with confidence.

## AEO and llms.txt

Evaluate answer-ready structure, entity clarity, FAQ/HowTo/comparison opportunities, AI crawler policy, AI referral surfaces, and `llms.txt` readiness.

## Content opportunities

Only after eligibility and technical issues are understood, identify keyword gaps, low-CTR/high-impression pages, cannibalization, internal-link opportunities, and content briefs or drafts.

## Outputs

Produce Markdown reports and CSV queues under `.seo-aeo/runs/<id>/` after approval. Use:
- `templates/manifest.md` for run context and approvals.
- `templates/evidence.json.md` for evidence records.
- `templates/seo-audit-report.md` for the main report.
- `templates/technical-issue.csv.md` for `reports/issues.csv`.
- `templates/opportunity.csv.md` for `reports/opportunities.csv`.
- `templates/implementation-handoff.md` only when the user asks for fixes.

Include evidence, assumptions, confidence, recommended fixes, verification steps, and implementation handoff items.

## Stop conditions

Pause if the target site cannot be identified, inputs are too ambiguous to classify, requested edits exceed analysis mode, or external tools would need to run without approval.
