# Schema Guidance Reference

## Use when
Use this when auditing JSON-LD, microdata, RDFa, Schema.org entities, or Google rich-result eligibility.

## Inputs
- Repo inventory schema candidates.
- Rendered page structured data when available.
- Existing JSON-LD/microdata snippets and schema emitter files.
- Validator outputs from Schema.org or Google rich result tools if the user provides them.

## Checks
- Inventory every schema emitter before recommending new markup.
- Identify page type, primary entity, entity IDs, canonical URL, and visible content that supports each property.
- Separate Schema.org validity from Google rich-result eligibility and from actual rich-result display.
- Check for duplicate emitters across layouts, route components, CMS fields, plugins, and tag managers.
- Check visible-content parity for reviews, ratings, prices, FAQs, events, breadcrumbs, organizations, products, and articles.
- Prefer stable `@id` values and canonical URLs for entities that recur across pages.
- Tie schema fixes to specific files/routes and validator verification.

## Output fields
- `schema_type`
- `url_or_route`
- `emitter_file_refs`
- `visible_content_support`
- `duplicate_risk`
- `schema_org_validity`
- `google_eligibility`
- `recommended_action`
- `verification`

## Do not
- Do not add schema only because a competitor has it.
- Do not mark invisible, unavailable, or unverified claims as structured data.
- Do not promise rich-result display after valid markup.
- Do not create duplicate JSON-LD when an existing emitter should be fixed or centralized.
