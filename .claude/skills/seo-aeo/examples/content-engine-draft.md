# Example: Content Engine Draft

## Input

User runs `/seo-aeo content OPP-004` after approving an opportunity from `reports/opportunities.csv`. The user asks for both a brief and a draft for a US English audience, and provides product facts, internal links, and source requirements.

## Expected skill behavior

1. Confirm the approved opportunity, target audience, market/language, brand voice, page type, desired output, source evidence, and whether a full draft is explicitly requested.
2. Use `reference/content-quality.md` to check search intent, audience need, unique value, technical eligibility, answer modules, internal links, schema candidates, and source gaps.
3. Create a brief using `templates/content-brief.md` before drafting.
4. Create a draft using `templates/content-draft.md` only because the user explicitly asked for one.
5. Set draft status to `review_required` and list unsupported claims, missing sources, human review needs, brand/voice checks, and publishing QA.
6. Keep all claims grounded in provided evidence and mark missing product facts or statistics as source gaps.
7. Do not publish, commit, or open a PR unless separately approved.

## Artifacts

- `.seo-aeo/runs/<id>/briefs/<slug>-brief.md`
- `.seo-aeo/runs/<id>/briefs/<slug>-draft.md`
- `.seo-aeo/runs/<id>/evidence/content-opportunity-OPP-004.json`
- Updated notes in `.seo-aeo/runs/<id>/reports/opportunities.csv` if needed

## Failure modes

- Generates a draft without an approved opportunity and evidence.
- Presents draft content as publish-ready instead of `review_required`.
- Invents product facts, event details, statistics, quotes, competitors, or customer outcomes.
- Creates generic batch content without per-item evidence and explicit approval.
