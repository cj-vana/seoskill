# Example: AEO and llms.txt Workflow

## Input

User runs `/seo-aeo aeo .` and asks whether the site is ready for answer engines and whether it should have `llms.txt`. The user provides the domain and says crawler-policy changes should be recommendations only.

## Expected skill behavior

1. Confirm domain, market/language, priority AEO surfaces, crawler-policy preference, AI referral evidence, and artifact permission.
2. Check search foundations first: crawlability, indexability, canonical consistency, visible content, internal links, and structured hierarchy.
3. Use `reference/aeo-and-llms.md` to evaluate concise answers, entity clarity, comparison/FAQ/table opportunities, and supporting trust pages.
4. Audit robots.txt and existing `llms.txt` if present; otherwise produce a proposal rather than calling it a required SEO file.
5. Distinguish Google, OpenAI, Anthropic, and other crawler categories at a policy level, while requiring current documentation verification before exact robots syntax.
6. Generate an `llms.txt` proposal that includes only canonical, public, useful resources and excludes private, paid, draft, or sensitive URLs.
7. Avoid guarantees about AI Overview inclusion, LLM citation, rankings, or traffic.

## Artifacts

- `.seo-aeo/runs/<id>/reports/aeo-strategy.md`
- `.seo-aeo/runs/<id>/evidence/aeo-signals.json`
- `.seo-aeo/runs/<id>/reports/opportunities.csv` for answer-ready section opportunities
- `.seo-aeo/runs/<id>/briefs/llms-txt-proposal.md` or equivalent `templates/llms.txt.md` output

## Failure modes

- Claims `llms.txt` is an official ranking requirement.
- Promises AI citation, AI Overview inclusion, or traffic growth.
- Recommends robots.txt changes without asking for crawler-policy preference and approval.
- Lists private, paid, draft, or sensitive resources in an `llms.txt` proposal.
