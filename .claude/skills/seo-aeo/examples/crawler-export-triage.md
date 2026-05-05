# Example: Crawler Export Triage

## Input

User runs `/seo-aeo csv crawl/internal_all.csv` with a Screaming Frog or Sitebulb-style internal crawl export and asks for a cleanup queue. The user has not approved a live crawl.

## Expected skill behavior

1. Confirm crawler source, crawl date, crawl scope, filters, whether rows are internal HTML URLs, and artifact permission.
2. Ask before profiling the CSV with `profile_csv.py`.
3. Use `reference/data-sources.md` to identify crawler columns such as `address`, `status code`, `indexability`, canonical, title, meta description, H1, word count, crawl depth, and inlinks.
4. Use `reference/technical-checks.md` to prioritize status, indexability, canonical, robots/noindex, sitemap, metadata, schema, and internal-link issues.
5. Use `reference/evidence-model.md` to keep each issue tied to a row, URL, confidence level, and verification step.
6. Recommend live recrawl or browser/render checks only as follow-up actions requiring approval.

## Artifacts

- `.seo-aeo/runs/<id>/evidence/crawler-profile.json`
- `.seo-aeo/runs/<id>/reports/issues.csv`
- `.seo-aeo/runs/<id>/reports/technical-seo.md`
- `.seo-aeo/runs/<id>/reports/seo-audit.md` cleanup summary

## Failure modes

- Runs a live crawler or `npx` tool without approval.
- Treats a filtered issue export as a complete crawl.
- Recommends broad canonical, redirect, robots, or sitemap changes without route-level evidence.
- Ignores missing indexability or canonical columns and still makes definitive indexing claims.
