# Run Manifest Template

Write this to `.seo-aeo/runs/<id>/manifest.json` or include the same fields in a Markdown report when JSON is not written.

## Required fields

```json
{
  "run_id": "YYYYMMDD-HHMMSS-slug",
  "created_at": "ISO-8601 timestamp",
  "target_repo": "absolute or repo-relative path",
  "target_domain": "https://example.com or unknown",
  "market": "ask per run; record unknown if not provided",
  "language": "ask per run; record unknown if not provided",
  "business_goal": "cleanup-first unless user provides another priority",
  "artifact_root": ".seo-aeo/runs/<id>/",
  "raw_value_policy": "no-redaction-local | redacted | user-specified",
  "edit_policy": "analysis-first | implementation-approved",
  "data_sources": [],
  "tool_runs": [],
  "approvals": [],
  "assumptions": [],
  "unknowns": []
}
```

## Data source object

```json
{
  "id": "source-1",
  "type": "repo | gsc_csv | ga4_csv | crawler_csv | ahrefs_csv | semrush_csv | generic_csv | live_url | prior_report",
  "path_or_url": "local path or URL",
  "date_range": "provided range or unknown",
  "filters": "provided filters or unknown",
  "row_count": null,
  "columns": [],
  "classification_confidence": "high | medium | low | unknown",
  "notes": []
}
```

## Approval object

```json
{
  "action": "write_artifacts | read_export | run_script | run_external_tool | edit_repo | publish_content",
  "status": "approved | declined | not_requested",
  "details": "what was approved and any limits"
}
```

## Rules

- Do not invent unknown market, language, date range, filters, or metrics.
- If local artifacts include raw query, URL, campaign, or export values, record `raw_value_policy` and warn before committing or sharing.
- Record every external command that was proposed or run, including whether it used ephemeral tooling.
- Keep implementation approval separate from artifact-writing approval.
