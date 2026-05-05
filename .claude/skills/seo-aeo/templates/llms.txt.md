# llms.txt Template

Use this to audit or propose a target site's `llms.txt`.

## Audit fields

- Target domain:
- Current `llms.txt` path:
- Sitemap path:
- Robots.txt path:
- Market/language:
- Priority AI surfaces:
- Crawler policy notes:
- Evidence IDs:

## Proposed structure

```text
# Site Name

> One-sentence description of the site, audience, and value.

## Core pages
- [Homepage](https://example.com/): Short reason this page matters.
- [About](https://example.com/about): Entity and trust anchor.

## Key resources
- [Resource title](https://example.com/resource): Why an LLM/user should read it.

## Product, event, or service pages
- [Page title](https://example.com/page): What it answers.

## Policies and freshness
- Last reviewed: YYYY-MM-DD
- Canonical sitemap: https://example.com/sitemap.xml
```

## Rules

- Treat `llms.txt` as a core curation artifact for this skill, not an official ranking requirement.
- Include only canonical, crawlable, useful public URLs.
- Do not include private, thin, duplicate, parameterized, noindexed, or blocked URLs.
- Align with robots.txt, sitemap, canonical policy, and visible site structure.
- If canonical URL inventory is missing, generate an evidence request before proposing final content.
