# Step 4 Execution Plan: Expand technical SEO, AEO, and external-tool reference guidance

## Goal
Add the detailed reference pack that guides the skill's interpretation of helper output and user-provided evidence across data sources, evidence quality, technical SEO, schema, Core Web Vitals, AEO/llms, external tools, privacy/security, and content quality.

## Current Code Observations
- `SKILL.md` is route-based and already defines the modes, default phase order, artifact path, and side-effect rules.
- Workflow files are intentionally concise and reference templates, but they do not yet point to deeper reference guidance.
- Step 3 helpers provide repo inventory, CSV profiling, and external tool command planning; reference docs must describe how to interpret their outputs safely.
- `templates/evidence.json.md` already defines evidence record fields and untrusted-input rules.
- No `.claude/skills/seo-aeo/reference/` directory exists yet.

## Files to Change
- `.claude/skills/seo-aeo/reference/data-sources.md` — supported exports, expected columns, metric caveats, and missing-data handling.
- `.claude/skills/seo-aeo/reference/evidence-model.md` — evidence tiers, confidence, provenance, and anti-hallucination rules.
- `.claude/skills/seo-aeo/reference/technical-checks.md` — cleanup-first technical SEO checklist and output mapping.
- `.claude/skills/seo-aeo/reference/schema-guidance.md` — Schema.org, rich-result eligibility, duplicate emitters, visible parity.
- `.claude/skills/seo-aeo/reference/cwv-guidance.md` — field-vs-lab CWV interpretation and repo mapping.
- `.claude/skills/seo-aeo/reference/aeo-and-llms.md` — answer-readiness, AI crawler policy, AI referrals, and `llms.txt` guidance.
- `.claude/skills/seo-aeo/reference/external-tools.md` — safe ephemeral tool workflows and when to use each.
- `.claude/skills/seo-aeo/reference/privacy-and-security.md` — no-redaction local policy, commit/share warnings, prompt injection handling.
- `.claude/skills/seo-aeo/reference/content-quality.md` — evidence-gated brief/draft quality gates.
- `.claude/skills/seo-aeo/workflows/*.md` — add reference file pointers where each workflow uses the guidance.

## Ordered Implementation Checklist
1. Create the `reference/` directory under the skill package.
2. Write each reference file with `Use when`, `Inputs`, `Checks`, `Output fields`, and `Do not` sections.
3. Keep guidance procedural and evidence-first, avoiding ranking, AI citation, or traffic guarantees.
4. Align data-source guidance with `profile_csv.py` source families and output fields.
5. Align external-tool guidance with `external_tools.mjs` list/plan/run behavior and approval gates.
6. Align evidence/privacy guidance with `templates/evidence.json.md` and the user's no-redaction local preference.
7. Update workflows with concise `Reference guidance` sections pointing to relevant reference files.
8. Run the reference verification command and manually inspect high-risk docs for overclaims.

## Interfaces and Data Contracts
- Reference files are internal skill guidance files, not generated reports.
- Each reference file must include the exact headings `## Use when`, `## Inputs`, `## Checks`, `## Output fields`, and `## Do not`.
- Workflows should reference files by relative skill paths such as `reference/data-sources.md`.
- No helper CLI contract changes are part of this step.

## Verification Plan
- Automated:
  - `find .claude/skills/seo-aeo/reference -type f | sort`
  - `python3 - <<'PY'\nfrom pathlib import Path\nbase = Path('.claude/skills/seo-aeo/reference')\nexpected = {'data-sources.md','evidence-model.md','technical-checks.md','schema-guidance.md','cwv-guidance.md','aeo-and-llms.md','external-tools.md','privacy-and-security.md','content-quality.md'}\nactual = {p.name for p in base.glob('*.md')}\nassert expected <= actual, expected - actual\nfor path in base.glob('*.md'):\n    text = path.read_text()\n    for heading in ['## Use when','## Inputs','## Checks','## Output fields','## Do not']:\n        assert heading in text, (path, heading)\nPY`
- Manual: read `aeo-and-llms.md`, `schema-guidance.md`, and `privacy-and-security.md` for overclaims, unsafe crawler-policy recommendations, and contradictions with no-redaction local behavior.
- Regression: confirm workflows still preserve approval gates and analysis-first behavior.

## Stop Conditions
- Stop if guidance would require live crawler/API/tool execution to be accurate.
- Stop if a reference recommendation would change robots.txt, canonicals, redirects, schema, or content without explicit user approval.
- Stop if an AEO or `llms.txt` statement would imply guaranteed AI Overview inclusion, LLM citation, or ranking benefit.
