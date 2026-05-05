# Forge Project

## Description
Build a reusable Claude Code skill for SEO/AEO strategy and technical SEO workflows, inspired by the Agensi post but not implemented as a generic content generator. The skill should help Claude act as an SEO strategist, AEO/content opportunity analyst, technical SEO auditor, and content brief engine when working in a website repository such as eventools.io.

The user wants this created in the current `/Users/cjvana/Documents/GitHub/seoskill` workspace as a Claude skill that can later be used while working in the eventools.io repo. It should support repository analysis plus CSV exports when available, but the exact workflow is intentionally open and should be shaped through questions.

## Constraints
- Deliverable should be a Claude Code skill, not a standalone SaaS product.
- Hybrid deliverable: skill documentation/workflow plus any supporting code/templates needed for practical use.
- Should cover all core areas if feasible: SEO audit, AEO strategy, technical SEO, content engine/briefs, schema/indexing/Core Web Vitals guidance.
- First data-source direction: repository plus CSV exports, with uncertainty about exact source formats.
- Avoid blindly copying the poster's approach; design a more reusable, repo-centered workflow.

## Context
- Greenfield/Brownfield: Greenfield workspace for a reusable skill, intended for use in existing website repos later.
- Platform: Claude Code skill usable from local repositories; target usage includes eventools.io.
- Deliverable type: hybrid
- Date: 2026-05-05

## Intake Q&A

### Where should this Forge run target the eventools.io codebase?
The user initially said they think they want this to be a skill usable while working in the repo, and that the repo is in the GitHub folder.

### What kind of deliverable should this be?
Hybrid.

### What should the first useful version do for eventools.io?
All of the suggested areas if feasible: SEO audit CLI/workflow, content engine, technical SEO, and strategy cockpit.

### Which data sources should the workflow support first?
The user was unsure.

### Which local repo should receive the reusable SEO/AEO Claude skill and Forge artifacts?
After discovering nearby eventools directories, the user chose to stay in the current `seoskill` workspace.

### What shape should the skill take?
A Claude skill.

### What should the first version assume it has available?
Repository plus CSV exports.

## Deep Questioning Decisions

### MVP scope
Deep automation. V1 should be more than a shallow report-only skill and should include helper automation where it materially improves SEO/AEO workflows.

### CSV/export support
All common tools. V1 should explicitly understand common exports from Google Search Console, GA4, Screaming Frog/Sitebulb-style crawlers, Ahrefs, Semrush, and generic/custom CSVs.

### Target repo edit policy
Analysis first. The skill should produce reports, queues, briefs, and implementation plans by default. It should only edit a target website repository when the user explicitly requests implementation after reviewing findings.

### Artifact location
Generated artifacts should live under `.seo-aeo/runs/<timestamp-or-session>/` in the target repository.

### Business goal priority
Cleanup first. The skill should prioritize technical SEO debt, indexability, structured data, crawler access, and site health before growth/content expansion.

### Market and language assumptions
Ask per run. The skill should ask for market/language/localization context instead of assuming US English or a single market.

### AEO focus
All major AEO surfaces: Google AI features, ChatGPT/Perplexity-style answer-engine discovery, general answer-readiness, AI crawler policy, and `llms.txt` readiness.

### llms.txt policy
Core artifact. V1 should audit and generate `llms.txt` guidance/templates as part of the AEO workflow.

### Helper dependency posture
Both Python and Node helpers are acceptable.

### External tool handling
Install tools, but via ephemeral tooling. V1 should provide/install-run workflows using ephemeral commands such as `npx`, `uvx`, temporary environments, or tool-specific commands, without modifying target repo dependencies or lockfiles by default.

### Skill name
Use `.claude/skills/seo-aeo/` for `/seo-aeo` invocation.

### Default outputs
Generate Markdown reports, CSV issue/opportunity queues, and content brief artifacts.

### Content-generation boundary
Full content engine. The skill may produce full draft content when requested as part of the workflow, while still requiring evidence, differentiation, and quality gates to avoid generic AI slop.

### Privacy/redaction
No redaction by default. The skill may include raw query/URL/export values in local run artifacts, while still warning users not to commit sensitive exports or artifacts unless they intentionally choose to.

### Examples/evals
Include examples/evals. V1 should include 3-5 scenarios covering technical audit, CSV opportunity analysis, AEO/llms.txt, external tool workflows, and content generation.
