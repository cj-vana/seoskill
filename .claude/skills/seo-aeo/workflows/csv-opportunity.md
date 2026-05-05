# CSV Opportunity Workflow

Use this for Search Console, GA4, crawler, Ahrefs, Semrush, and generic CSV exports.

## Intake

Ask for export source, date range, filters, property/view, market/language, and whether raw values may appear in local artifacts. Default local behavior is no redaction, with commit/share warnings.

## Profile before analysis

After user approval, profile each file before interpreting it:

```bash
python3 .claude/skills/seo-aeo/scripts/profile_csv.py path/to/export.csv --json
```

Use `--markdown` for human-readable summaries or `--output .seo-aeo/runs/<id>/evidence/<source-id>.json` after artifact writing is approved.

Classify each file before interpreting it. Supported families:
- Google Search Console queries/pages/devices/countries.
- GA4 landing page or acquisition exports.
- Screaming Frog/Sitebulb-style internal crawl exports.
- Ahrefs keyword/page/backlink-style exports.
- Semrush position/keyword/page exports.
- Generic/custom CSVs.

Record row count, headers, likely source, detected metrics, missing expected columns, unknown columns, sample values, and confidence.

## Reference guidance

Use `reference/data-sources.md`, `reference/evidence-model.md`, `reference/privacy-and-security.md`, and `reference/content-quality.md` when interpreting exports and converting them into opportunities.

## Analysis patterns

- High impressions with low CTR, using `reference/data-sources.md` to separate snippet mismatch, rank-position effects, SERP/AI-answer displacement, brand behavior, and intent mismatch.
- Ranking positions with weak clicks.
- Query/page mismatch.
- Cannibalization candidates.
- Pages with traffic but technical blockers.
- Crawled pages with missing metadata/schema.
- Keyword gaps suitable for briefs or full drafts.

## Outputs

Generate `opportunities.csv`, related evidence records, and Markdown analysis. Use:
- `templates/evidence.json.md` for source-backed observations.
- `templates/opportunity.csv.md` for `reports/opportunities.csv`.
- `templates/content-brief.md` when an opportunity is approved for briefing.
- `templates/content-draft.md` only when the user asks for draft content.

Do not invent missing search volume, rank, or conversion metrics.

## Stop conditions

Pause if column meaning is ambiguous, date ranges are unknown, exports appear filtered in incompatible ways, or the user asks to upload data to third-party services.
