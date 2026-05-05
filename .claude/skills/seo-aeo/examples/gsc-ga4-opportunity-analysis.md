# Example: GSC and GA4 Opportunity Analysis

## Input

User runs `/seo-aeo csv exports/gsc_queries.csv exports/ga4_landing_pages.csv` and says the files cover the last 3 months for the US English property. The user approves local profiling but has not approved external uploads or repo edits.

## Expected skill behavior

1. Confirm export sources, date range, filters, property/view, market/language, and raw-value handling.
2. Ask before running `profile_csv.py` on each file.
3. Inspect profile output before interpreting rows: likely source, confidence, headers, detected metrics, unknown columns, missing expected columns, warnings, and sample rows.
4. Use `reference/data-sources.md` to avoid mixing GSC and GA4 definitions as if they are the same metric system.
5. For high-impression/low-CTR findings, separate rank-position effects, snippet mismatch, SERP or AI-answer displacement, brand behavior, and intent mismatch.
6. Generate prioritized opportunities only where evidence supports the query/page/topic relationship.
7. Mark missing conversion or revenue impact as unknown if GA4 does not provide it.

## Artifacts

- `.seo-aeo/runs/<id>/evidence/gsc-queries-profile.json`
- `.seo-aeo/runs/<id>/evidence/ga4-landing-pages-profile.json`
- `.seo-aeo/runs/<id>/reports/opportunities.csv`
- `.seo-aeo/runs/<id>/reports/seo-audit.md` opportunity section
- Optional brief files only after the user approves selected opportunities.

## Failure modes

- Invents missing search volume, rank, conversion, or revenue metrics.
- Treats third-party or GA4 metrics as GSC metrics.
- Assumes low CTR means title/meta problems without checking average position, intent, brand behavior, and SERP features.
- Copies large raw exports into the conversation or commits artifacts without warning.
