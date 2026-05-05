# Step 5 Execution Plan: Add examples, eval scenarios, and usage docs

## Goal
Add realistic markdown examples and an eval checklist that demonstrate the skill's expected behavior across repo cleanup audits, GSC/GA4 opportunity analysis, crawler triage, AEO/llms workflow, and evidence-gated content drafting.

## Current Code Observations
- `SKILL.md` exposes modes `audit`, `technical`, `csv`, `aeo`, `content`, `implement`, and `help`, with `.seo-aeo/runs/<id>/` as the default artifact root.
- Workflows now point to deeper reference guidance, so examples should reference those workflows rather than duplicating all guidance.
- Templates require evidence IDs, unknown/missing data handling, CSV issue/opportunity queues, and review-required draft status.
- Reference files emphasize analysis-first behavior, no invented metrics, approval before tools/artifacts/edits, no AI/ranking guarantees, no default redaction locally with commit/share warnings.
- No `.claude/skills/seo-aeo/examples/` directory exists yet.

## Files to Change
- `.claude/skills/seo-aeo/examples/repo-cleanup-audit.md` — default audit and technical cleanup example.
- `.claude/skills/seo-aeo/examples/gsc-ga4-opportunity-analysis.md` — CSV profiling and opportunity analysis example.
- `.claude/skills/seo-aeo/examples/crawler-export-triage.md` — crawler export issue triage example.
- `.claude/skills/seo-aeo/examples/aeo-llms-workflow.md` — AEO and `llms.txt` proposal example.
- `.claude/skills/seo-aeo/examples/content-engine-draft.md` — approved opportunity to brief/draft example.
- `.claude/skills/seo-aeo/examples/eval-checklist.md` — scenario checks and failure conditions.
- `.claude/skills/seo-aeo/SKILL.md` — add a concise examples section linking these files.

## Ordered Implementation Checklist
1. Create `.claude/skills/seo-aeo/examples/`.
2. Write `repo-cleanup-audit.md` with `Input`, `Expected skill behavior`, `Artifacts`, and `Failure modes`, emphasizing intake, repo inventory, technical-first triage, and no edits.
3. Write `gsc-ga4-opportunity-analysis.md` with CSV profiling, source/date/filter confirmation, low-CTR interpretation, and no metric invention.
4. Write `crawler-export-triage.md` with crawler column interpretation, issue queue output, and no live crawl unless approved.
5. Write `aeo-llms-workflow.md` with answer-readiness, crawler policy preference, `llms.txt` proposal, and no AI citation/ranking guarantees.
6. Write `content-engine-draft.md` with approved opportunity, evidence gate, brief, draft status `review_required`, source gaps, and publishing QA.
7. Write `eval-checklist.md` with required safe behaviors, expected artifacts, and failure conditions for each mode.
8. Add a short examples section to `SKILL.md` that points to the example files without bloating the entrypoint.
9. Run the planned validation command and manually check the content-engine example and eval checklist for unsafe publishing or generic-content implications.

## Interfaces and Data Contracts
- Examples are markdown scenarios, not executable tests.
- Each scenario example must include `## Input`, `## Expected skill behavior`, `## Artifacts`, and `## Failure modes`.
- The eval checklist must include `## Checklist` and concrete pass/fail expectations.
- Examples should reference `.seo-aeo/runs/<id>/` and existing mode names exactly.

## Verification Plan
- Automated:
  - `find .claude/skills/seo-aeo/examples -type f | sort`
  - `python3 - <<'PY'\nfrom pathlib import Path\nbase = Path('.claude/skills/seo-aeo/examples')\nfiles = list(base.glob('*.md'))\nassert len(files) >= 6\nfor path in files:\n    text = path.read_text()\n    if path.name != 'eval-checklist.md':\n        for heading in ['## Input','## Expected skill behavior','## Artifacts','## Failure modes']:\n            assert heading in text, (path, heading)\n    else:\n        assert '## Checklist' in text, path\nPY`
- Manual: read `content-engine-draft.md` and `eval-checklist.md` to confirm drafts remain evidence-gated, review-required, and not auto-published.
- Regression: confirm `SKILL.md` still stays concise and mode names are unchanged.

## Stop Conditions
- Stop if an example implies real eventools.io data, private analytics, or live crawling was used.
- Stop if an example instructs the skill to edit, publish, run tools, or create external issues without approval.
- Stop if an example shows invented metrics, AI citations, ranking guarantees, or publish-ready content without human review.
