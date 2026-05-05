# AEO and llms.txt Workflow

Use this for answer-engine readiness, Google AI features, ChatGPT/Perplexity-style discovery, AI crawler policy, and `llms.txt`.

## Intake

Confirm target domain, market/language, priority surfaces, crawler policy preference, available analytics/referral evidence, and artifact permission.

## Reference guidance

Use `reference/aeo-and-llms.md`, `reference/technical-checks.md`, `reference/schema-guidance.md`, `reference/evidence-model.md`, and `reference/privacy-and-security.md` when interpreting AEO and crawler-policy findings.

## Checks

1. Search foundation: crawlability, indexability, canonical consistency, useful visible text, and structured page hierarchy.
2. Answer readiness: concise answer blocks, question-form sections, definitions, comparison tables, sourceable claims, entity clarity, and internal support pages.
3. AI crawler policy: robots.txt user-agent treatment, distinction between search/user-agent fetchers and training crawlers, and business-policy tradeoffs.
4. `llms.txt`: whether it exists, which canonical resources should be listed, how it complements sitemap/about/docs pages, and what should stay out.
5. AI referral evidence: GA4/referrer exports, server logs, or anecdotal evidence when available.

## Outputs

Produce `aeo-strategy.md`, `llms.txt` proposal or audit notes, crawler-policy recommendations, and opportunities for answer-ready sections. Use:
- `templates/evidence.json.md` for AEO, crawler-policy, and llms evidence.
- `templates/llms.txt.md` for `llms.txt` audits and proposals.
- `templates/opportunity.csv.md` for answer-ready section opportunities.
- `templates/seo-audit-report.md` for the AEO report section.

## Guardrails

Do not promise AI Overview inclusion, LLM citation, rankings, or traffic. Treat `llms.txt` as a core artifact for this skill but not as an official ranking requirement.

## Stop conditions

Pause before changing robots.txt, publishing `llms.txt`, allowing/disallowing crawlers, or making claims that require unavailable evidence.
