# Opportunity CSV Template

Path: `.seo-aeo/runs/<id>/reports/opportunities.csv`

```csv
id,type,priority,query_or_topic,url_or_route,intent,impressions,clicks,ctr,position,source,confidence,recommended_output
```

## Field rules

- `id`: stable opportunity ID such as `OPP-001`.
- `type`: `ctr_improvement`, `content_gap`, `cannibalization`, `internal_link`, `answer_block`, `faq`, `comparison`, `schema`, `llms`, `refresh`, or `other`.
- `priority`: `p0`, `p1`, `p2`, `p3`, or `unknown`.
- `query_or_topic`: query, topic, entity, page cluster, or `unknown`.
- `url_or_route`: existing/proposed URL, route, or `unknown`.
- `intent`: `informational`, `commercial`, `transactional`, `navigational`, `local`, `event_discovery`, `mixed`, or `unknown`.
- `impressions`, `clicks`, `ctr`, `position`: preserve source values or use `unknown` if unavailable.
- `source`: source ID from manifest or evidence ID.
- `confidence`: `high`, `medium`, or `low`.
- `recommended_output`: `metadata_test`, `brief`, `draft`, `technical_fix`, `internal_links`, `schema_plan`, `llms_entry`, or `manual_review`.

## Rules

- Do not create fake search volume, rank, CTR, or competitor metrics.
- Preserve raw values locally when useful under the run's raw-value policy.
- Mark filtered or partial exports in the report notes.
- Require evidence before generating briefs or drafts.
