# AEO and llms.txt Reference

## Use when
Use this for answer-engine readiness, Google AI feature preparedness, ChatGPT/Perplexity-style discovery surfaces, AI crawler policy, AI referral evidence, and `llms.txt` audits or proposals.

## Inputs
- Technical SEO and crawl/index eligibility findings.
- Rendered page content, headings, answer blocks, entity/about/supporting pages, FAQs, comparisons, and structured data.
- robots.txt and any existing `llms.txt`.
- GA4/referrer/server-log evidence for AI referrals when available.
- User preference for crawler access, training crawlers, and commercially sensitive content.

## Checks
- Start with search foundations: crawlable, indexable, canonical, useful visible content, and stable internal links.
- Evaluate answer-readiness: concise definitions, direct answers, question-form sections, comparison tables, steps, examples, sourceable claims, and entity clarity.
- Check entity support: organization/about pages, product/service descriptions, author/expert signals, contact/trust pages, and internal links to canonical explanations.
- Distinguish search fetchers, AI answer products, and training crawlers at a policy level; ask before recommending allow/disallow changes.
- Verify current user-agent documentation before specific allow/disallow syntax; crawler names and product behavior can change.
- For `llms.txt`, inventory canonical resources to curate, identify exclusions, and propose a file that complements sitemaps/docs/about pages.
- Treat `llms.txt` as a core artifact for this skill's AEO workflow, but not an official ranking requirement.
- Use AI referral reports only when source/medium/referrer evidence is available; otherwise mark referral impact unknown.

## Crawler policy distinctions

| Category | High-level distinction | Policy handling |
| --- | --- | --- |
| Google search and AI-related fetchers | Google uses multiple crawlers for Search indexing, snippets, previews, and AI-related search experiences; blocking one class can affect more than the intended surface. | Verify current Google crawler documentation and ask the user's business policy before recommending changes. |
| OpenAI crawlers | OpenAI crawler behavior can include user-triggered browsing/fetching and separate training or discovery crawlers depending on current documentation. | Do not assume a single allow/disallow decision covers every OpenAI use case; document the user's preference. |
| Anthropic crawlers | Anthropic crawler names and uses should be verified from current documentation before policy recommendations. | Treat as policy-sensitive and ask whether the site wants AI assistant access, training access, both, or neither. |
| Other AI/search bots | Perplexity, Common Crawl, and other agents may have separate user agents and unclear downstream uses. | Avoid blanket recommendations unless the user chooses an explicit open or restrictive crawler posture. |

## Output fields
- `aeo_signal`
- `url_or_route`
- `entity_or_topic`
- `answer_readiness_gap`
- `crawler_policy_observation`
- `llms_txt_status`
- `confidence`
- `recommended_action`
- `verification`

## Do not
- Do not promise AI Overview inclusion, LLM citation, answer-engine visibility, rankings, or traffic.
- Do not change robots.txt, crawler policy, or `llms.txt` without explicit approval.
- Do not expose private, paid, draft, or sensitive URLs in `llms.txt`.
- Do not optimize for AI surfaces while ignoring crawlability, indexability, canonical consistency, and useful visible content.
