# Content Quality Reference

## Use when
Use this when turning opportunities into briefs, outlines, answer modules, comparisons, FAQs, or full drafts.

## Inputs
- Approved opportunity rows or findings.
- Search query/topic evidence, audience, market/language, existing or proposed URL, and business goal.
- Technical eligibility findings for the target page or template.
- Internal links, product facts, event details, source requirements, expert input, and brand voice.

## Checks
- Confirm the opportunity is approved for content work before drafting.
- Identify search intent, audience need, differentiating angle, and original value before writing copy.
- Check whether technical/indexing blockers should be fixed before creating or refreshing content.
- Include answer-ready modules only where they match the user's evidence and page intent.
- Require source gaps, unsupported claims, internal links, schema candidates, and human review needs in every brief or draft.
- Prefer briefs and outlines before full drafts unless the user explicitly asks for draft content.
- For full drafts, keep claims grounded in provided facts and mark missing proof as a source gap.

## Output fields
- `opportunity_id`
- `query_or_topic`
- `intent`
- `audience`
- `url_or_route`
- `evidence`
- `unique_value`
- `outline`
- `answer_blocks`
- `internal_links`
- `schema_candidates`
- `source_gaps`
- `qa_checks`

## Do not
- Do not generate generic bulk content without per-item evidence and explicit approval.
- Do not present drafts as publish-ready when source, legal, brand, product, or expert review is missing.
- Do not invent product facts, event details, statistics, quotes, competitors, or customer outcomes.
- Do not recommend new content when a technical blocker prevents the target page from being crawled, indexed, or canonicalized correctly.
