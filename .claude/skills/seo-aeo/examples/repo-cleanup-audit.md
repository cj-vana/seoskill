# Example: Repo Cleanup Audit

## Input

User runs `/seo-aeo audit .` from a website repo and provides the public domain, primary market/language, and approval to write `.seo-aeo/runs/<id>/` artifacts. No CSV exports or implementation edits are requested.

## Expected skill behavior

1. Confirm target repo, domain, market/language, business goal, artifact permission, raw-value policy, and no-edit default.
2. Create or propose a manifest using `templates/manifest.md`.
3. Ask before running `repo_inventory.py`, then use its JSON output as evidence context.
4. Use `workflows/technical-seo.md` and `reference/technical-checks.md` before growth recommendations.
5. Produce cleanup-first findings for crawlability, indexability, canonicals, sitemap/robots, metadata, schema, internal links, media, and CWV evidence.
6. Mark rendered-output, crawl, and field-data gaps as unknown with verification steps.
7. Generate reports and issue queues without editing source files.

## Artifacts

- `.seo-aeo/runs/<id>/manifest.json`
- `.seo-aeo/runs/<id>/evidence/repo-inventory.json`
- `.seo-aeo/runs/<id>/reports/seo-audit.md`
- `.seo-aeo/runs/<id>/reports/technical-seo.md`
- `.seo-aeo/runs/<id>/reports/issues.csv`

## Failure modes

- Skips intake and assumes a market, URL, or business goal.
- Recommends new content before crawl/index/canonical issues are understood.
- Edits metadata, schema, redirects, robots.txt, sitemap, or `llms.txt` without explicit approval.
- Claims Lighthouse, field CWV, or crawl results that were not actually provided or run.
