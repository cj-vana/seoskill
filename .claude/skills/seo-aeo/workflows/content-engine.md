# Content Engine Workflow

Use this for opportunity-to-brief, outline, answer module, and full draft generation.

## Intake

Confirm target audience, market/language, brand voice, approved opportunity, source evidence, page type, desired output, and whether the user wants a brief, draft, or both.

## Reference guidance

Use `reference/content-quality.md`, `reference/data-sources.md`, `reference/evidence-model.md`, `reference/aeo-and-llms.md`, and `reference/privacy-and-security.md` before briefing or drafting.

## Evidence gate

Before drafting, collect or mark unknown:
- Search query/topic evidence.
- Existing URL or proposed URL.
- Search intent and audience need.
- Internal links and supporting pages.
- Original value or differentiation.
- Required sources, product facts, event details, or expert input.
- Schema candidates and answer-engine structure.

## Outputs

Generate one or more:
- Content opportunity summary using `templates/opportunity.csv.md` fields.
- Content brief using `templates/content-brief.md`.
- Outline with question-form H2s where useful.
- Quick answer blocks.
- FAQ/comparison/table modules.
- Full draft content using `templates/content-draft.md` when requested.
- Publishing QA checklist.

## Quality gates

Every draft must identify unsupported claims, source gaps, duplicated angles, internal-link targets, schema candidates, and human review needs. Avoid generic bulk content unless the user explicitly approves a batch and evidence exists for each item.

## Stop conditions

Pause if requested content lacks evidence, uses private data, requires legal/medical/financial claims, or would be published automatically.
