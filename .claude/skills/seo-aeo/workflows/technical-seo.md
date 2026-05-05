# Technical SEO Workflow

Use this for cleanup-first technical SEO audits.

## Intake

Confirm target repo/path, domain or URL, market/language, whether rendered output is available, and whether artifacts may be written.

## Helper inventory

After user approval, generate a deterministic repo inventory before manual interpretation:

```bash
python3 .claude/skills/seo-aeo/scripts/repo_inventory.py . --json
```

Use `--markdown` for a readable inventory or `--output .seo-aeo/runs/<id>/evidence/repo-inventory.json` after artifact writing is approved.

## Reference guidance

Use `reference/technical-checks.md`, `reference/schema-guidance.md`, `reference/cwv-guidance.md`, `reference/external-tools.md`, `reference/evidence-model.md`, and `reference/privacy-and-security.md` when interpreting technical findings.

## Checks

1. Crawl and index eligibility: robots.txt, noindex, canonical tags, sitemap presence, redirects, status codes, blocked assets, and renderability.
2. Route and template inventory: page types, dynamic routes, content sources, metadata generation, canonical generation, and structured data sources.
3. Metadata and headings: titles, descriptions, H1/H2 structure, duplicates, missing fields, and intent mismatch.
4. Schema: existing JSON-LD/microdata, duplicate emitters, visible-content parity, Schema.org validity, and Google rich-result eligibility.
5. Internal links and URL architecture: orphan risk, hub pages, breadcrumbs, pagination, faceted URLs, and canonical conflicts.
6. Media and Core Web Vitals evidence: image sizing, preload candidates, script loading, LCP/INP/CLS suspects, and Lighthouse versus field-data caveats.

## Outputs

Write a technical report and `issues.csv` with severity, impact, effort, confidence, affected URL/route/file, evidence, recommended action, and verification. Use:
- `templates/evidence.json.md` for evidence records.
- `templates/seo-audit-report.md` for the technical findings section.
- `templates/technical-issue.csv.md` for `reports/issues.csv`.
- `templates/implementation-handoff.md` if the user approves fixes.

## Implementation handoff

If the user asks to fix issues, switch to `implementation.md` and create a scoped patch plan before editing.

## Stop conditions

Pause before live crawls, dependency installs, destructive route/redirect changes, or source edits. For optional lab/link tools, use `.claude/skills/seo-aeo/scripts/external_tools.mjs list` and `.claude/skills/seo-aeo/scripts/external_tools.mjs plan --tool <name> --url <url> --out .seo-aeo/runs/<id>/logs/<tool>` before any `run --execute` command.
