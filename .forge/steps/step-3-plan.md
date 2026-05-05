# Step 3 Execution Plan: Implement deterministic helper automation and tests

## Goal
Add Python and Node helper scripts for CSV export profiling, repository inventory, and ephemeral external-tool command planning/execution gates, with fixtures and built-in test coverage.

## Current Code Observations
- `SKILL.md` and workflows define analysis-first behavior, explicit approvals for scripts/tools, and `.seo-aeo/runs/<id>/` artifacts.
- Templates define evidence fields and exact issue/opportunity CSV headers that helper outputs should support.
- No `package.json`, `pyproject.toml`, or test config exists, so tests must use standard library Python `unittest` and Node's built-in `node:test`.
- Existing workflow files mention profiling CSVs and repo inventory but do not yet provide concrete helper commands.

## Files to Change
- `.claude/skills/seo-aeo/scripts/profile_csv.py` — stdlib CSV/TSV profiler and source classifier.
- `.claude/skills/seo-aeo/scripts/repo_inventory.py` — stdlib repo inventory scanner.
- `.claude/skills/seo-aeo/scripts/external_tools.mjs` — Node helper for ephemeral external tool command listing/planning/running with `--execute` gate.
- `tests/fixtures/gsc_queries.csv` — GSC query export fixture.
- `tests/fixtures/ga4_pages.csv` — GA4 landing page export fixture.
- `tests/fixtures/screaming_frog_internal.csv` — crawler export fixture.
- `tests/fixtures/ahrefs_keywords.csv` — Ahrefs export fixture.
- `tests/fixtures/semrush_positions.csv` — Semrush export fixture.
- `tests/test_profile_csv.py` — Python unit tests for profiler classification and edge cases.
- `tests/test_repo_inventory.py` — Python unit tests for repo inventory.
- `tests/test_external_tools.mjs` — Node built-in tests for external tool planner behavior.
- `.claude/skills/seo-aeo/workflows/csv-opportunity.md` — add helper command examples.
- `.claude/skills/seo-aeo/workflows/technical-seo.md` — add repo inventory helper command examples.

## Ordered Implementation Checklist
1. Create `.claude/skills/seo-aeo/scripts/` and `tests/fixtures/`.
2. Implement `profile_csv.py` with `profile_file`, dialect/BOM handling, duplicate header normalization, row/column counts, samples, source classification, metric detection, warnings, JSON output, Markdown output, `--max-sample-rows`, and `--output`.
3. Implement `repo_inventory.py` with ignored directory handling, framework marker detection, SEO file discovery, route/content/metadata candidate collection, schema snippet detection, package script extraction, JSON output, Markdown output, `--max-files`, and `--output`.
4. Implement `external_tools.mjs` with `list`, `plan`, and `run` subcommands; support at least Lighthouse, Unlighthouse, and link check planning; require explicit `--url`; run only with `--execute`.
5. Add fixture CSVs for GSC, GA4, Screaming Frog/Sitebulb-style, Ahrefs, and Semrush headers.
6. Add Python `unittest` coverage for classifier results, duplicate header handling, repo inventory markers, and missing files.
7. Add Node `node:test` coverage for listing, planning, no-execute behavior, and invalid args.
8. Update CSV and technical workflow files with safe helper usage examples and approval gates.
9. Run the planned verification commands and inspect representative JSON output.

## Interfaces and Data Contracts
- `profile_csv.py INPUT [--json] [--markdown] [--max-sample-rows N] [--output PATH]` writes to stdout unless `--output` is provided.
- `repo_inventory.py TARGET [--json] [--markdown] [--max-files N] [--output PATH]` writes to stdout unless `--output` is provided.
- `external_tools.mjs list|plan|run --tool <name> --url <url> --out <dir> [--execute]` prints command plans by default; `run` without `--execute` must not execute external commands.
- Helper outputs use source/classification/evidence-friendly fields: source type, confidence, row/column counts, headers, detected metrics, warnings, paths, and matched files.

## Verification Plan
- Automated:
  - `python3 -m unittest tests/test_profile_csv.py tests/test_repo_inventory.py`
  - `node --test tests/test_external_tools.mjs`
  - `python3 .claude/skills/seo-aeo/scripts/profile_csv.py tests/fixtures/gsc_queries.csv --json`
  - `python3 .claude/skills/seo-aeo/scripts/repo_inventory.py . --json`
  - `node .claude/skills/seo-aeo/scripts/external_tools.mjs list`
- Manual: inspect JSON output from `profile_csv.py` and `repo_inventory.py` to confirm fields align with evidence and queue templates.
- Regression: ensure helper scripts write only to stdout unless `--output` is explicitly provided and do not create `.seo-aeo/` artifacts during tests.

## Stop Conditions
- Stop if a helper would need third-party dependencies to satisfy the contract; use stdlib behavior instead.
- Stop if external tool helper cannot avoid dependency/lockfile mutation; keep it plan-only.
- Stop if a workflow update would claim a Step 3 helper can perform analysis that remains manual or planned for later.
