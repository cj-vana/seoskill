# Step 1 Execution Plan: Scaffold the project skill and core orchestration contract

## Goal
Create the `.claude/skills/seo-aeo/` Claude Code skill package with a concise `SKILL.md` entrypoint and workflow skeletons for audit, technical SEO, CSV opportunity analysis, AEO/llms, content engine, and implementation planning.

## Current Code Observations
- `.forge/PROJECT.md` records this as a greenfield hybrid deliverable in the current `seoskill` workspace.
- User decisions require `/seo-aeo`, deep automation, common SEO export support, analysis-first target repo behavior, `.seo-aeo/runs/<id>/` artifacts, cleanup-first prioritization, ask-market-per-run, core `llms.txt`, full content engine, no default redaction, and ephemeral tool installs.
- `.forge/research/SYNTHESIS.md` recommends a route-based `SKILL.md`, explicit workflow sequencing, provenance capture, and clear side-effect gates.
- `.claude/skills/seo-aeo/` does not exist, so Step 1 can create the package without merging existing skill content.

## Files to Change
- `.claude/skills/seo-aeo/SKILL.md` — primary skill entrypoint, mode routing, phase order, approval boundaries.
- `.claude/skills/seo-aeo/workflows/audit.md` — default end-to-end workflow skeleton.
- `.claude/skills/seo-aeo/workflows/technical-seo.md` — cleanup-first technical workflow skeleton.
- `.claude/skills/seo-aeo/workflows/csv-opportunity.md` — common SEO export analysis workflow skeleton.
- `.claude/skills/seo-aeo/workflows/aeo-llms.md` — AEO, crawler policy, and llms.txt workflow skeleton.
- `.claude/skills/seo-aeo/workflows/content-engine.md` — content opportunity, brief, and full-draft workflow skeleton.
- `.claude/skills/seo-aeo/workflows/implementation.md` — implementation-planning workflow skeleton for user-approved fixes.

## Ordered Implementation Checklist
1. Create `.claude/skills/seo-aeo/workflows/`.
2. Write `SKILL.md` with frontmatter, invocation examples, required intake questions, mode map, default phase order, output path contract, and side-effect approval rules.
3. Write `audit.md` with the full end-to-end skeleton: intake, manifest, inventory, technical cleanup, CSV evidence, AEO/llms, content opportunities, report queue, and implementation handoff.
4. Write `technical-seo.md` with cleanup-first sections for crawl/index eligibility, canonicals, sitemaps, metadata, schema, CWV, internal links, and verification.
5. Write `csv-opportunity.md` with placeholders for GSC, GA4, crawler, Ahrefs, Semrush, and generic CSV profiling.
6. Write `aeo-llms.md` with broad AEO coverage, AI crawler policy, answer-ready structure, and core `llms.txt` outputs.
7. Write `content-engine.md` with evidence-gated content briefs and draft generation flow.
8. Write `implementation.md` with analysis-first-to-implementation handoff rules and patch verification requirements.
9. Run Step 1 verification commands and manually read `SKILL.md` for required decision coverage.

## Interfaces and Data Contracts
- Skill invocation: `/seo-aeo [mode] [target path/domain or data path]`.
- Supported modes: `audit`, `technical`, `csv`, `aeo`, `content`, `implement`, `help`.
- Default run output root after approval: `.seo-aeo/runs/<YYYYMMDD-HHMMSS>-<slug>/` in the target repo.
- Target repo edit policy: analysis-first; no source edits unless the user explicitly asks for implementation or uses `implement` mode.
- Tool/install policy: ephemeral external tools may be proposed, but running installs/crawls requires user approval.
- Privacy policy: no redaction by default for local artifacts, but warn before committing or sharing raw exports/artifacts.

## Verification Plan
- Automated:
  - `test -f .claude/skills/seo-aeo/SKILL.md`
  - `find .claude/skills/seo-aeo -maxdepth 2 -type f | sort`
  - `python3 - <<'PY'\nfrom pathlib import Path\ntext = Path('.claude/skills/seo-aeo/SKILL.md').read_text()\nfor needle in ['audit', 'technical', 'csv', 'aeo', 'content', 'implement', '.seo-aeo/runs']:\n    assert needle in text, needle\nPY`
- Manual: read `SKILL.md` and verify it asks for target domain, market/language, business goal, available inputs, artifact permission, and edit policy before analysis.
- Regression: ensure no scripts/templates/reference files are introduced in Step 1, keeping scope to the public skill contract and workflow skeletons.

## Stop Conditions
- If a pre-existing `.claude/skills/seo-aeo/` appears before writing, stop and inspect it before overwriting.
- If skill frontmatter format is unclear from local examples, keep minimal frontmatter (`name`, `description`) rather than inventing unsupported fields.
- If writing workflow skeletons reveals missing user decisions that change scope, pause for user input instead of inventing product behavior.
