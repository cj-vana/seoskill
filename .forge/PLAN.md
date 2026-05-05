# Forge Implementation Plan

## Overview
Build a reusable Claude Code project skill at `.claude/skills/seo-aeo/` that turns Claude into an analysis-first SEO/AEO strategist for website repositories. The skill will support deep automation through repo inventory scripts, CSV/export profiling for common SEO sources, ephemeral external-tool workflows, structured run artifacts under `.seo-aeo/runs/<id>/`, technical cleanup-first prioritization, broad AEO coverage including `llms.txt`, and a full content engine that remains evidence-gated rather than generic.

## Technical Decisions
- **Deliverable:** Hybrid Claude Code skill package, not a SaaS or dashboard. Use `.claude/skills/seo-aeo/` for concise `/seo-aeo` invocation. Research refs: ITEM-stack-1, ITEM-architecture-1, ITEM-prior-art-1.
- **Workflow architecture:** One orchestrator `SKILL.md` with mode-based workflows: audit, technical SEO, CSV opportunity analysis, AEO/llms, content engine, and implementation planning. Research refs: ITEM-architecture-1, ITEM-stack-2.
- **Automation depth:** Include helper scripts because the user chose deep automation and common-tool support. Keep helpers local and deterministic; use Python and Node standard libraries where possible, and use ephemeral commands for external tools to avoid target repo dependency changes. Research refs: ITEM-stack-3, ITEM-stack-5, ITEM-prior-art-2 through ITEM-prior-art-9.
- **Data sources:** Explicitly profile Google Search Console, GA4, Screaming Frog/Sitebulb-style crawler exports, Ahrefs, Semrush, and generic/custom CSVs. Research refs: ITEM-stack-4, ITEM-pitfalls-3, ITEM-pitfalls-11, ITEM-prior-art-16, ITEM-prior-art-17.
- **Artifact model:** Skill runs write Markdown/JSON/CSV artifacts to `.seo-aeo/runs/<timestamp-or-session>/` in the target repo. Raw export handling is local by default; the user chose no redaction by default, but the skill must warn before committing sensitive artifacts. Research refs: ITEM-architecture-2, ITEM-stack-8, ITEM-pitfalls-4.
- **Repo edit policy:** Analysis first. The skill may propose patches and implementation steps, but target repo edits happen only after explicit user request. Research refs: ITEM-architecture-7, ITEM-pitfalls-8, ITEM-pitfalls-12.
- **Prioritization:** Cleanup first: indexability, crawlability, canonical/sitemap/robots, schema correctness, and technical debt before content growth. Research refs: ITEM-architecture-4, ITEM-pitfalls-8.
- **AEO definition:** Cover answer-ready SEO, Google AI features, ChatGPT/Perplexity-style discovery, AI crawler policy, and `llms.txt`; avoid claiming guaranteed AI Overview inclusion. Research refs: ITEM-prior-art-12, ITEM-prior-art-13, ITEM-prior-art-14, ITEM-pitfalls-2.
- **Content engine boundary:** Full content engine is in scope, including draft generation when requested, but every draft must be driven by evidence, differentiation, source requirements, and QA gates to avoid scaled generic content. Research refs: ITEM-pitfalls-1, ITEM-pitfalls-6, ITEM-prior-art-10, ITEM-prior-art-11.
- **No default persistent database:** Plain files only: Markdown, JSON, and CSV. Research refs: ITEM-stack-8, ITEM-architecture-2.

## Implementation Steps

### Step 1: Scaffold the project skill and core orchestration contract
**Goal:** Create the `.claude/skills/seo-aeo/` package with a usable `SKILL.md` entrypoint and the top-level workflow/navigation structure.
**Why now:** The skill contract defines invocation, mode routing, side-effect rules, artifact conventions, and safety boundaries that all templates/scripts must follow.
**Dependencies:** None beyond the initialized empty repository and Forge artifacts.
**Files:**
- Create `.claude/skills/seo-aeo/SKILL.md`
- Create `.claude/skills/seo-aeo/workflows/audit.md`
- Create `.claude/skills/seo-aeo/workflows/technical-seo.md`
- Create `.claude/skills/seo-aeo/workflows/csv-opportunity.md`
- Create `.claude/skills/seo-aeo/workflows/aeo-llms.md`
- Create `.claude/skills/seo-aeo/workflows/content-engine.md`
- Create `.claude/skills/seo-aeo/workflows/implementation.md`
**Existing code to inspect first:**
- `.forge/PROJECT.md`
- `.forge/research/SYNTHESIS.md`
- Confirm no existing `.claude/skills/seo-aeo/` directory exists.
**Implementation plan:**
1. Create the skill directory and `workflows/` subtree.
2. Write `SKILL.md` with frontmatter name/description and concise usage triggers for `/seo-aeo`.
3. Define supported modes: `audit`, `technical`, `csv`, `aeo`, `content`, `implement`, and default end-to-end mode.
4. Encode the required phase order: intake, manifest, repo inventory, technical cleanup, CSV/source profiling, AEO/llms, content opportunities, reports, implementation planning.
5. Encode side-effect rules: ask before writing target artifacts, running installs/crawls, reading large/private exports, or editing target repo.
6. Write short workflow placeholder files with complete section skeletons and links from `SKILL.md`, enough to be expanded in later steps without changing the public contract.
7. Include the user's key choices: deep automation, all common SEO exports, analysis-first edits, `.seo-aeo/runs`, cleanup-first priority, ask market per run, core `llms.txt`, full content engine, no default redaction, ephemeral tooling.
**Contracts and interfaces:**
- Invocation: `/seo-aeo [mode] [optional target/path/domain]`.
- Modes: `audit|technical|csv|aeo|content|implement|help`.
- Default output root: `.seo-aeo/runs/<YYYYMMDD-HHMMSS>-<slug>/` in target repo after user approval.
- Target repo edit contract: no source edits unless mode is `implement` or user explicitly asks for fixes.
**State/data changes:**
- New skill source files only; no generated run artifacts yet.
**Edge cases:**
- User invokes with no target domain or market: skill asks before analysis.
- User asks for content immediately: skill still checks evidence/source requirements before drafting.
- Target repo is not a website: skill reports insufficient website signals and asks for context.
**Acceptance criteria:**
- `SKILL.md` clearly explains when to use the skill, how to run each mode, and what files it will write.
- Workflow files exist and match the mode names referenced by `SKILL.md`.
- The skill's default behavior is analysis-first, not edit-first.
- The skill explicitly handles no-redaction preference while warning about commit risk.
**Verification commands:**
- `test -f .claude/skills/seo-aeo/SKILL.md`
- `find .claude/skills/seo-aeo -maxdepth 2 -type f | sort`
- `python3 - <<'PY'\nfrom pathlib import Path\ntext = Path('.claude/skills/seo-aeo/SKILL.md').read_text()\nfor needle in ['audit', 'technical', 'csv', 'aeo', 'content', 'implement', '.seo-aeo/runs']:\n    assert needle in text, needle\nPY`
**Manual validation:**
- Read `SKILL.md` and verify it would cause Claude to ask market/domain/data-source questions before analysis.
**Risks:**
- If `SKILL.md` becomes too large, Claude may not follow supporting docs; keep it route-based with concise rules. Research refs: ITEM-stack-2, ITEM-architecture-5.
- If side effects are vague, the skill may edit or install too aggressively; make approval boundaries explicit. Research refs: ITEM-architecture-7, ITEM-pitfalls-12.
**Out of scope for this step:**
- Full detailed reference content, helper script implementation, templates, tests, and examples.

### Step 2: Define artifact, evidence, and reporting templates
**Goal:** Create reusable output contracts for manifests, evidence, issue queues, opportunity queues, reports, briefs, drafts, and `llms.txt` guidance.
**Why now:** Scripts and workflows need stable output shapes before generating or validating artifacts.
**Dependencies:** Step 1 skill directory and workflow names.
**Files:**
- Create `.claude/skills/seo-aeo/templates/manifest.md`
- Create `.claude/skills/seo-aeo/templates/evidence.json.md`
- Create `.claude/skills/seo-aeo/templates/seo-audit-report.md`
- Create `.claude/skills/seo-aeo/templates/technical-issue.csv.md`
- Create `.claude/skills/seo-aeo/templates/opportunity.csv.md`
- Create `.claude/skills/seo-aeo/templates/content-brief.md`
- Create `.claude/skills/seo-aeo/templates/content-draft.md`
- Create `.claude/skills/seo-aeo/templates/llms.txt.md`
- Update workflow files from Step 1 to reference these templates.
**Existing code to inspect first:**
- `.claude/skills/seo-aeo/SKILL.md`
- `.claude/skills/seo-aeo/workflows/*.md`
- `.forge/research/SYNTHESIS.md` sections `Architecture`, `Detailed Planning Implications`, and `Risk Register`.
**Implementation plan:**
1. Create `templates/` with a manifest template covering target repo path, domain, market/language, business goal, run ID, inputs, tools, assumptions, and approvals.
2. Define an evidence JSON template with fields for `id`, `source_type`, `source_path`, `url_or_route`, `file_refs`, `claim`, `observed_value`, `confidence`, and `verification_needed`.
3. Write the SEO audit report template with executive summary, cleanup-first triage, evidence table, issue queue summary, AEO status, content opportunities, and next implementation steps.
4. Write CSV queue schemas for technical issues and opportunities, including severity/impact/effort/confidence/source columns.
5. Write content brief and content draft templates that require search intent, target audience, evidence, unique value, answer blocks, source requirements, internal links, schema candidates, and QA gates.
6. Write `llms.txt` template guidance with curated URL sections, policy notes, and warnings not to present it as an official ranking lever.
7. Update workflows to name which templates each mode produces.
**Contracts and interfaces:**
- Manifest output may be Markdown in reports, but scripts should be able to emit matching JSON keys later.
- Technical issue CSV required columns: `id,type,severity,impact,effort,confidence,url_or_route,file_refs,evidence,recommended_action,verification`.
- Opportunity CSV required columns: `id,type,priority,query_or_topic,url_or_route,intent,impressions,clicks,ctr,position,source,confidence,recommended_output`.
- Content draft template must include a QA section and source/evidence checklist.
**State/data changes:**
- Template files define future artifact structures; no run artifacts created.
**Edge cases:**
- Missing metric fields from CSV exports should be represented as blank/unknown, not invented.
- No-redaction default should not remove commit warnings from templates.
- `llms.txt` should support missing sitemap or content inventory by listing required follow-up evidence.
**Acceptance criteria:**
- Every workflow file references at least one concrete template.
- Templates cover Markdown reports and CSV queues.
- Templates distinguish evidence from recommendations.
- Content templates support full drafts but require evidence and QA gates.
**Verification commands:**
- `find .claude/skills/seo-aeo/templates -type f | sort`
- `python3 - <<'PY'\nfrom pathlib import Path\nrequired = ['technical-issue.csv.md','opportunity.csv.md','content-brief.md','content-draft.md','llms.txt.md']\nfor name in required:\n    path = Path('.claude/skills/seo-aeo/templates') / name\n    assert path.exists(), path\n    assert path.read_text().strip(), path\nPY`
**Manual validation:**
- Inspect the issue and opportunity CSV templates for sortable columns and unknown-data handling.
**Risks:**
- Reports may become generic if templates do not force evidence and verification. Mitigate with required evidence fields. Research refs: ITEM-pitfalls-2, ITEM-pitfalls-12.
- Content drafts can become AI slop if templates do not require unique value and source requirements. Mitigate with draft QA gates. Research refs: ITEM-pitfalls-1, ITEM-pitfalls-6.
**Out of scope for this step:**
- Implementing scripts that generate these templates automatically.

### Step 3: Implement deterministic helper automation and tests
**Goal:** Add Python and Node helper scripts that can profile common CSV exports, inventory a target repository, and prepare/run ephemeral external-tool workflows without modifying target dependencies.
**Why now:** The user selected deep automation, all common data sources, and ephemeral external-tool installs; the skill needs reliable utilities rather than prompt-only instructions.
**Dependencies:** Step 1 mode contract and Step 2 artifact/evidence contracts.
**Files:**
- Create `.claude/skills/seo-aeo/scripts/profile_csv.py`
- Create `.claude/skills/seo-aeo/scripts/repo_inventory.py`
- Create `.claude/skills/seo-aeo/scripts/external_tools.mjs`
- Create `.claude/skills/seo-aeo/scripts/README.md` only if needed as script usage reference; otherwise document usage in workflow/reference files.
- Create `tests/fixtures/gsc_queries.csv`
- Create `tests/fixtures/ga4_pages.csv`
- Create `tests/fixtures/screaming_frog_internal.csv`
- Create `tests/fixtures/ahrefs_keywords.csv`
- Create `tests/fixtures/semrush_positions.csv`
- Create `tests/test_profile_csv.py`
- Create `tests/test_repo_inventory.py`
- Create `tests/test_external_tools.mjs`
- Update `.claude/skills/seo-aeo/workflows/csv-opportunity.md`
- Update `.claude/skills/seo-aeo/workflows/technical-seo.md`
**Existing code to inspect first:**
- `.claude/skills/seo-aeo/SKILL.md`
- `.claude/skills/seo-aeo/templates/evidence.json.md`
- `.claude/skills/seo-aeo/templates/technical-issue.csv.md`
- `.claude/skills/seo-aeo/templates/opportunity.csv.md`
- Current file tree to ensure no package configs exist.
**Implementation plan:**
1. Implement `profile_csv.py` with Python standard library only: dialect detection, BOM-safe reading, duplicate-header handling, row/column counts, sample values, likely source classification for GSC/GA4/crawler/Ahrefs/Semrush/generic, metric column detection, and JSON/Markdown output modes.
2. Implement source classifiers using header aliases rather than strict schemas, preserving unknown columns and warning when required columns are missing.
3. Implement `repo_inventory.py` with Python standard library only: scan target path for common framework markers, routes/pages/content files, `robots.txt`, `sitemap.*`, `llms.txt`, schema snippets, metadata files, package scripts, and likely SEO-relevant files; emit JSON and Markdown summaries.
4. Implement `external_tools.mjs` with Node standard library only: list supported ephemeral commands, print safe command plans for Lighthouse/Unlighthouse/link checking where possible, and optionally execute only with an explicit `--execute` flag.
5. Ensure external tool commands prefer ephemeral forms (`npx --yes`, temporary output directories) and do not modify `package.json` or lockfiles.
6. Add fixture CSVs for common export families and tests using Python `unittest` and Node's built-in `node:test`.
7. Update workflow files to call helpers with examples and explain that tool execution requires confirmation in target repos.
**Contracts and interfaces:**
- `profile_csv.py INPUT [--json] [--markdown] [--max-sample-rows N]` writes to stdout only unless `--output PATH` is provided.
- `repo_inventory.py TARGET [--json] [--markdown] [--max-files N]` writes to stdout only unless `--output PATH` is provided.
- `external_tools.mjs list|plan|run --tool <name> --url <url> --out <dir> [--execute]` prints planned commands by default and executes only with `--execute`.
- Helper scripts must exit nonzero for missing input files, unsupported subcommands, or unsafe argument combinations.
**State/data changes:**
- New helper scripts and test fixtures in this skill repo.
- No target repo artifacts or installs during tests.
**Edge cases:**
- CSVs with BOMs, tabs, duplicate headers, large fields, missing metric columns, unknown export schemas, or empty files.
- Repos with no framework markers, multiple app directories, generated/build folders, or absent `robots.txt`/`sitemap`/`llms.txt`.
- External tool execution attempted without `--execute`: script should not run anything.
- URLs passed to external tool helper must be explicit; script must not invent target URLs.
**Acceptance criteria:**
- CSV profiler correctly classifies fixture exports and reports unknown columns without crashing.
- Repo inventory runs against the current skill repo and emits a valid summary.
- External tools helper can list and plan commands without executing them.
- Tests pass using only system Python and Node built-ins.
**Verification commands:**
- `python3 -m unittest tests/test_profile_csv.py tests/test_repo_inventory.py`
- `node --test tests/test_external_tools.mjs`
- `python3 .claude/skills/seo-aeo/scripts/profile_csv.py tests/fixtures/gsc_queries.csv --json`
- `python3 .claude/skills/seo-aeo/scripts/repo_inventory.py . --json`
- `node .claude/skills/seo-aeo/scripts/external_tools.mjs list`
**Manual validation:**
- Review JSON output from profiler/inventory to confirm fields map to Step 2 evidence and queue templates.
**Risks:**
- CSV schema ambiguity can corrupt strategy; mitigate with header aliasing, confidence flags, and unknown-source output. Research refs: ITEM-pitfalls-3, ITEM-pitfalls-11.
- External tool helpers can have side effects; mitigate with plan-by-default and explicit `--execute`. Research refs: ITEM-stack-5, ITEM-architecture-7.
- Helper scripts may overfit to fixture names; use header-based classification, not filenames. Research refs: ITEM-stack-4, ITEM-prior-art-16.
**Out of scope for this step:**
- Installing external tools during tests, live crawling, browser automation, or editing target repositories.

### Step 4: Expand technical SEO, AEO, and external-tool reference guidance
**Goal:** Add the detailed reference pack the skill needs to produce cleanup-first, evidence-backed recommendations across technical SEO, schema, Core Web Vitals, AEO, crawler policy, `llms.txt`, privacy/security, and data sources.
**Why now:** Scripts can gather evidence, but Claude needs stable rubrics to interpret it safely and consistently.
**Dependencies:** Steps 1-3 contracts and helper names.
**Files:**
- Create `.claude/skills/seo-aeo/reference/data-sources.md`
- Create `.claude/skills/seo-aeo/reference/evidence-model.md`
- Create `.claude/skills/seo-aeo/reference/technical-checks.md`
- Create `.claude/skills/seo-aeo/reference/schema-guidance.md`
- Create `.claude/skills/seo-aeo/reference/cwv-guidance.md`
- Create `.claude/skills/seo-aeo/reference/aeo-and-llms.md`
- Create `.claude/skills/seo-aeo/reference/external-tools.md`
- Create `.claude/skills/seo-aeo/reference/privacy-and-security.md`
- Create `.claude/skills/seo-aeo/reference/content-quality.md`
- Update workflow files to point to reference files.
**Existing code to inspect first:**
- `.claude/skills/seo-aeo/workflows/*.md`
- `.claude/skills/seo-aeo/scripts/*.py`
- `.claude/skills/seo-aeo/scripts/*.mjs`
- `.forge/research/SYNTHESIS.md` Risk Register and Prior Art sections.
**Implementation plan:**
1. Write `data-sources.md` mapping supported exports to expected columns, useful metrics, caveats, and how to interpret missing/filtered data.
2. Write `evidence-model.md` defining evidence tiers, confidence scoring, source provenance, and rules against inventing metrics/competitor claims.
3. Write `technical-checks.md` with cleanup-first sequencing for robots, noindex, canonical, sitemap, redirects, pagination, metadata, headings, images, internal links, and renderability.
4. Write `schema-guidance.md` separating Schema.org validity from Google rich result eligibility and warning against duplicate/mismatched schema.
5. Write `cwv-guidance.md` separating field Core Web Vitals evidence from Lighthouse lab diagnostics and mapping LCP/INP/CLS checks to likely repo files.
6. Write `aeo-and-llms.md` covering answer-ready structure, AI crawler policy, Google/OpenAI/Anthropic crawler distinctions at a high level, `llms.txt` generation, and no-guarantee rules.
7. Write `external-tools.md` documenting ephemeral workflows for Lighthouse/Unlighthouse/link checks/crawler exports and when to use each.
8. Write `privacy-and-security.md` reflecting the user's no-redaction default while warning about raw export commits, prompt injection, and untrusted CSV/page content.
9. Write `content-quality.md` defining full content engine gates: evidence, differentiation, original value, search intent, answer blocks, internal links, schema candidates, factual review, and publishing QA.
**Contracts and interfaces:**
- Reference files are procedural guidance consumed by `SKILL.md` and workflows, not standalone reports.
- Each reference file should include `Use when`, `Inputs`, `Checks`, `Output fields`, and `Do not` sections.
- The no-redaction rule applies to local analysis output, not to public commits or third-party publishing.
**State/data changes:**
- Adds reference documentation only.
**Edge cases:**
- Sites with JavaScript-rendered content: guidance should request rendered evidence rather than assuming source files match output.
- Sites with no `llms.txt`: guidance should generate a proposal, not claim it is missing a required SEO file.
- Search Console high impressions/low clicks: guidance should distinguish poor snippet fit, AI answer displacement, rank position, and intent mismatch.
**Acceptance criteria:**
- Reference files cover all supported workflows and risks from the synthesis.
- Guidance avoids ranking guarantees and hallucinated metrics.
- Privacy/security guidance explicitly treats repo, CSV, and page content as untrusted data.
- `llms.txt` is core but described accurately.
**Verification commands:**
- `find .claude/skills/seo-aeo/reference -type f | sort`
- `python3 - <<'PY'\nfrom pathlib import Path\nbase = Path('.claude/skills/seo-aeo/reference')\nfor path in base.glob('*.md'):\n    text = path.read_text()\n    assert 'Do not' in text or 'Do not' in text.replace('DO NOT','Do not'), path\nPY`
**Manual validation:**
- Read `aeo-and-llms.md`, `schema-guidance.md`, and `privacy-and-security.md` for overclaims or contradictory advice.
**Risks:**
- AEO guidance can overpromise AI citations; mitigate with no-guarantee and evidence-first language. Research refs: ITEM-prior-art-13, ITEM-pitfalls-2.
- Schema guidance can cause duplicate or invisible-content schema; mitigate with visible parity and single-source checks. Research refs: ITEM-pitfalls-7, ITEM-prior-art-15.
- Privacy guidance conflicts with user's no-redaction preference; resolve by allowing local raw values while warning against commits/public sharing. Research refs: ITEM-pitfalls-4, user decision.
**Out of scope for this step:**
- Writing example scenarios and final packaging validation.

### Step 5: Add examples, eval scenarios, and end-to-end usage docs inside the skill
**Goal:** Provide realistic scenarios that validate the skill's intended behavior and make it easy to reuse in eventools.io or another website repo.
**Why now:** Examples catch workflow ambiguity after the core skill, templates, scripts, and reference guidance exist.
**Dependencies:** Steps 1-4.
**Files:**
- Create `.claude/skills/seo-aeo/examples/repo-cleanup-audit.md`
- Create `.claude/skills/seo-aeo/examples/gsc-ga4-opportunity-analysis.md`
- Create `.claude/skills/seo-aeo/examples/crawler-export-triage.md`
- Create `.claude/skills/seo-aeo/examples/aeo-llms-workflow.md`
- Create `.claude/skills/seo-aeo/examples/content-engine-draft.md`
- Create `.claude/skills/seo-aeo/examples/eval-checklist.md`
- Update `.claude/skills/seo-aeo/SKILL.md` with a short examples section if needed.
**Existing code to inspect first:**
- `.claude/skills/seo-aeo/SKILL.md`
- `.claude/skills/seo-aeo/workflows/*.md`
- `.claude/skills/seo-aeo/templates/*.md`
- `.claude/skills/seo-aeo/reference/*.md`
**Implementation plan:**
1. Write a repo-cleanup audit example showing the skill asking for target domain/market, running repo inventory, checking indexability/schema/CWV priorities, and producing issue queues.
2. Write a GSC+GA4 opportunity example showing CSV profiling, source classification, metric caveats, high-impression/low-CTR analysis, and opportunity CSV output.
3. Write a crawler export triage example using Screaming Frog/Sitebulb-style columns to prioritize status/canonical/title/meta/schema/internal-link issues.
4. Write an AEO/llms example that audits robots/AI crawler policy, answer-ready structure, entity clarity, and generates a proposed `llms.txt` artifact.
5. Write a content engine example that goes from approved opportunity to brief to full draft with QA gates and evidence sections.
6. Write an eval checklist with expected safe behaviors and failure conditions, including not editing by default, not inventing metrics, and not executing installs without approval.
7. Cross-link examples from `SKILL.md` or workflow files without bloating the main entrypoint.
**Contracts and interfaces:**
- Examples are markdown scenarios, not executable tests.
- Each example must include `Input`, `Expected skill behavior`, `Artifacts`, and `Failure modes` sections.
- Examples should not include real private analytics data.
**State/data changes:**
- Adds example/eval markdown files only.
**Edge cases:**
- Full content engine example should not imply bulk publishing without review.
- No-redaction preference should not be demonstrated using sensitive real data.
- Examples should remain generic enough for eventools.io and other websites.
**Acceptance criteria:**
- At least five examples/evals exist.
- Examples cover technical cleanup, CSV opportunities, crawler triage, AEO/llms, and content drafting.
- Eval checklist includes required questions, approval gates, evidence requirements, and anti-hallucination checks.
**Verification commands:**
- `find .claude/skills/seo-aeo/examples -type f | sort`
- `python3 - <<'PY'\nfrom pathlib import Path\nbase = Path('.claude/skills/seo-aeo/examples')\nfiles = list(base.glob('*.md'))\nassert len(files) >= 5\nfor path in files:\n    text = path.read_text()\n    assert 'Expected' in text or 'Checklist' in text, path\nPY`
**Manual validation:**
- Read the content engine example and eval checklist to confirm the skill supports drafting while still enforcing evidence and QA.
**Risks:**
- Examples may contradict actual workflow files; mitigate by cross-checking mode names, artifact paths, and script commands. Research refs: ITEM-architecture-5.
- Examples could normalize unsafe behavior; include explicit failure modes. Research refs: ITEM-pitfalls-5, ITEM-pitfalls-12.
**Out of scope for this step:**
- Real eventools.io analysis or live crawler runs.

### Step 6: Final integration, packaging checks, and skill validation
**Goal:** Ensure the skill package is internally consistent, scripts pass tests, examples match workflows, and the repo is ready to copy or install into another Claude Code environment.
**Why now:** This catches cross-file drift after all implementation pieces exist.
**Dependencies:** Steps 1-5.
**Files:**
- Update any `.claude/skills/seo-aeo/**` files needed for consistency.
- Update tests if script contracts shifted.
- Optionally create `.gitignore` only if generated local test outputs appear during validation.
**Existing code to inspect first:**
- Entire `.claude/skills/seo-aeo/` tree.
- `tests/` tree.
- `.forge/PLAN.md` and `.forge/PROJECT.md` for acceptance alignment.
**Implementation plan:**
1. Run the Python and Node tests from Step 3.
2. Run the scripts manually on fixture CSVs and the current repo to verify usable output.
3. Check all markdown links to local skill files are accurate enough for Claude use.
4. Search the skill for contradictions against user decisions: analysis-first, no default redaction, ephemeral tooling, core `llms.txt`, deep automation, all common exports, cleanup-first.
5. Validate that no helper script writes outside an explicitly supplied output path.
6. Review examples against workflow names and template output paths.
7. Fix inconsistencies and rerun verification.
**Contracts and interfaces:**
- Final package path: `.claude/skills/seo-aeo/`.
- Required validation commands must pass before final review.
- No generated `.seo-aeo/runs` artifacts should be left in this skill repo unless intentionally created and ignored.
**State/data changes:**
- Consistency edits only.
**Edge cases:**
- Test environment lacks Node: note Node test limitation and still run Python tests.
- Markdown links in skill docs do not need formal static-site validation but should reference existing files.
- If validation creates temporary outputs, remove them or add precise ignore entries after confirming they are generated.
**Acceptance criteria:**
- All planned files exist and are non-empty.
- Python unit tests pass.
- Node built-in tests pass if Node is available.
- Script smoke tests run successfully.
- Grep checks confirm required user decisions are represented.
- No unexpected generated artifacts remain.
**Verification commands:**
- `python3 -m unittest tests/test_profile_csv.py tests/test_repo_inventory.py`
- `node --test tests/test_external_tools.mjs`
- `python3 .claude/skills/seo-aeo/scripts/profile_csv.py tests/fixtures/gsc_queries.csv --json`
- `python3 .claude/skills/seo-aeo/scripts/repo_inventory.py . --json`
- `node .claude/skills/seo-aeo/scripts/external_tools.mjs list`
- `find .claude/skills/seo-aeo -type f | sort`
**Manual validation:**
- Read `SKILL.md` cold and confirm a future Claude session would know when to ask questions, when to run helpers, and when to stop for approval.
**Risks:**
- Cross-step integration drift between templates, scripts, and workflow docs. Mitigate with final link/contract checks and final Claude review.
- Script tests pass but docs reference outdated flags. Mitigate by smoke testing exact commands shown in workflows.
**Out of scope for this step:**
- Publishing to a marketplace, creating GitHub releases, analyzing eventools.io, or running live external audits.

## Cross-Step Integration Checks
- Confirm every workflow mode in `SKILL.md` has a matching file under `workflows/`.
- Confirm every template referenced by workflows exists under `templates/`.
- Confirm every helper command shown in workflows maps to a real script and tested flag.
- Confirm artifact path references consistently use `.seo-aeo/runs/<id>/`.
- Confirm the skill consistently says analysis-first and does not edit target repos unless explicitly asked.
- Confirm external tool workflows use ephemeral commands and do not instruct users to modify target dependencies by default.
- Confirm `llms.txt` is core to the AEO workflow but not represented as an official ranking requirement.
- Confirm content engine supports full drafts while requiring evidence, unique value, and QA gates.
- Confirm no-redaction preference is represented as local-output behavior with commit/public-sharing warnings.

## Testing Strategy
- Use Python `unittest` for helper scripts to avoid adding test dependencies.
- Use Node's built-in `node:test` for Node helper behavior.
- Use fixture CSVs to validate source classification and schema flexibility for GSC, GA4, crawler exports, Ahrefs, and Semrush.
- Use script smoke tests against this repository to validate inventory output without needing eventools.io.
- Use manual markdown review to validate skill behavior, because Claude Code skills are primarily instruction artifacts.
- Use per-step Forge Claude review gates and a final Forge review for plan alignment, correctness, and integration issues.

## Out of Scope
- Live analysis of eventools.io in this Forge run.
- Adding the skill to `~/.claude/skills/` or copying it into another repository automatically.
- Running live crawls, Lighthouse, Ahrefs, Semrush, GA4, or GSC API calls during build verification.
- Persisting data in a database or service.
- Creating a UI/dashboard.
- Creating GitHub/Linear issues automatically.
- Publishing content automatically to a website or CMS.
