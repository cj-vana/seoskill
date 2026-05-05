# Technical Issue CSV Template

Path: `.seo-aeo/runs/<id>/reports/issues.csv`

```csv
id,type,severity,impact,effort,confidence,url_or_route,file_refs,evidence,recommended_action,verification
```

## Field rules

- `id`: stable finding ID such as `ISSUE-001`.
- `type`: `crawlability`, `indexability`, `canonical`, `sitemap`, `robots`, `redirect`, `metadata`, `headings`, `schema`, `internal_links`, `media`, `cwv`, `rendering`, `llms`, or `other`.
- `severity`: `critical`, `high`, `medium`, `low`, or `info`.
- `impact`: expected SEO/AEO impact as `high`, `medium`, `low`, or `unknown`.
- `effort`: `small`, `medium`, `large`, or `unknown`.
- `confidence`: `high`, `medium`, or `low` based on evidence quality.
- `url_or_route`: affected URL, route, template, or `unknown`.
- `file_refs`: semicolon-separated `path:line` refs when available.
- `evidence`: evidence IDs or concise raw observation.
- `recommended_action`: specific owner-ready action.
- `verification`: exact command, browser check, export, or manual check.

## Rules

- Keep rows sortable and one finding per row.
- Do not combine unrelated issues into one row.
- Do not invent affected URLs, file refs, or metrics.
- Use `unknown` for missing fields rather than guessing.
