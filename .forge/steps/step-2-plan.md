# Step 2 Execution Plan: Define artifact, evidence, and reporting templates

## Goal
Create reusable Markdown/JSON/CSV templates for manifests, evidence, reports, technical issue queues, opportunity queues, content briefs, content drafts, and `llms.txt`, then wire Step 1 workflows to reference them.

## Current Code Observations
- `SKILL.md` already defines `.seo-aeo/runs/<id>/` as the default artifact root and names reports, issue/opportunity CSVs, briefs, and logs.
- Workflow files currently describe outputs generically but do not point to concrete template files.
- The synthesis requires manifest and evidence contracts before issue scoring, and templates that force evidence, confidence, assumptions, verification, and unknown-data handling.
- User decisions require full content draft support, no local redaction by default, core `llms.txt`, analysis-first target repo behavior, and warning before committing or sharing raw values.

## Files to Change
- `.claude/skills/seo-aeo/templates/manifest.md` — run manifest contract.
- `.claude/skills/seo-aeo/templates/evidence.json.md` — evidence record contract.
- `.claude/skills/seo-aeo/templates/seo-audit-report.md` — end-to-end report template.
- `.claude/skills/seo-aeo/templates/technical-issue.csv.md` — technical issue queue columns and rules.
- `.claude/skills/seo-aeo/templates/opportunity.csv.md` — opportunity queue columns and rules.
- `.claude/skills/seo-aeo/templates/content-brief.md` — evidence-backed brief template.
- `.claude/skills/seo-aeo/templates/content-draft.md` — full draft template with QA gates.
- `.claude/skills/seo-aeo/templates/llms.txt.md` — core llms.txt proposal/audit template.
- `.claude/skills/seo-aeo/workflows/audit.md` — add template references.
- `.claude/skills/seo-aeo/workflows/technical-seo.md` — add template references.
- `.claude/skills/seo-aeo/workflows/csv-opportunity.md` — add template references.
- `.claude/skills/seo-aeo/workflows/aeo-llms.md` — add template references.
- `.claude/skills/seo-aeo/workflows/content-engine.md` — add template references.
- `.claude/skills/seo-aeo/workflows/implementation.md` — add template references to approved-fix handoff outputs where relevant.

## Ordered Implementation Checklist
1. Create `.claude/skills/seo-aeo/templates/`.
2. Write `manifest.md` with required run context, data provenance, approvals, artifact paths, market/language, raw-value policy, and unknowns.
3. Write `evidence.json.md` with a JSON shape for source-backed findings and confidence.
4. Write `seo-audit-report.md` with cleanup-first triage, evidence, assumptions, issue/opportunity summaries, AEO/llms, content, and implementation handoff sections.
5. Write `technical-issue.csv.md` and `opportunity.csv.md` with exact sortable headers and field rules.
6. Write `content-brief.md` and `content-draft.md` with evidence, unique value, answer modules, internal links, schema candidates, unsupported claims, and QA gates.
7. Write `llms.txt.md` with audit/proposal structure, curated URL sections, policy warnings, and unavailable-evidence handling.
8. Edit all workflow files to list which templates they produce or consult.
9. Run verification commands and manually check CSV templates for unknown-data handling.

## Interfaces and Data Contracts
- Technical issue CSV header: `id,type,severity,impact,effort,confidence,url_or_route,file_refs,evidence,recommended_action,verification`.
- Opportunity CSV header: `id,type,priority,query_or_topic,url_or_route,intent,impressions,clicks,ctr,position,source,confidence,recommended_output`.
- Evidence JSON records include `id`, `type`, `source_type`, `source_path`, `url_or_route`, `file_refs`, `claim`, `observed_value`, `confidence`, `recommended_fix`, and `verification_needed`.
- Manifest includes `run_id`, `target_repo`, `target_domain`, `market`, `language`, `business_goal`, `artifact_root`, `raw_value_policy`, `edit_policy`, `data_sources`, `tool_runs`, `approvals`, `assumptions`, and `unknowns`.
- Content draft template includes a QA section and evidence/source checklist before publication.

## Verification Plan
- Automated:
  - `find .claude/skills/seo-aeo/templates -type f | sort`
  - `python3 - <<'PY'\nfrom pathlib import Path\nrequired = ['technical-issue.csv.md','opportunity.csv.md','content-brief.md','content-draft.md','llms.txt.md']\nfor name in required:\n    path = Path('.claude/skills/seo-aeo/templates') / name\n    assert path.exists(), path\n    assert path.read_text().strip(), path\nPY`
  - `python3 - <<'PY'\nfrom pathlib import Path\ntech = Path('.claude/skills/seo-aeo/templates/technical-issue.csv.md').read_text()\nopp = Path('.claude/skills/seo-aeo/templates/opportunity.csv.md').read_text()\nassert 'id,type,severity,impact,effort,confidence,url_or_route,file_refs,evidence,recommended_action,verification' in tech\nassert 'id,type,priority,query_or_topic,url_or_route,intent,impressions,clicks,ctr,position,source,confidence,recommended_output' in opp\nPY`
- Manual: inspect issue/opportunity CSV templates for sortable columns, unknown-data handling, and no metric invention.
- Regression: ensure Step 1 mode names and `.seo-aeo/runs/<id>/` contract remain unchanged.

## Stop Conditions
- Stop if templates require data not available from the planned helpers or workflow intake.
- Stop if adding templates would contradict the user's no-redaction default; preserve local raw values but warn about commits/sharing.
- Stop if a workflow reference needs a script that is not planned until Step 3; mention it as planned helper rather than an available command.
