# Step 3 Execution Plan: Add public repository docs and community health files

## Goal
Make the repository understandable, safe, and ready for public GitHub users and contributors.

## Current Code Observations
- `SKILL.md` describes the skill modes, required intake, approval gates, output contract, safety model, and examples.
- Workflow files document the evidence-first behavior, CSV profiling, AEO/llms.txt handling, content drafting constraints, and implementation handoffs.
- Step 2 added real install, uninstall, and validation scripts, so public docs can reference runnable commands.
- No `.github/` directory or public repository docs currently exist.
- Public identity should be `cj-vana/seoskill`, but this step must not create or push a GitHub repository.

## Files to Change
- `README.md` — public overview, install, validation, usage, safety/privacy model, helper scripts, and contribution pointers.
- `LICENSE` — MIT license.
- `CONTRIBUTING.md` — setup, validation, test expectations, docs expectations, and no-sensitive-data guidance.
- `SECURITY.md` — GitHub-first private vulnerability reporting guidance and sensitive-data warnings.
- `SUPPORT.md` — GitHub-first support guidance.
- `CODE_OF_CONDUCT.md` — concise public community conduct standards.
- `.github/PULL_REQUEST_TEMPLATE.md` — PR checklist and validation expectations.
- `.github/ISSUE_TEMPLATE/bug_report.yml` — bug report template with sensitive-data warning.
- `.github/ISSUE_TEMPLATE/feature_request.yml` — feature request template with scope and safety prompts.
- `.github/ISSUE_TEMPLATE/config.yml` — issue template config.
- `.forge/steps/step-3-plan.md` — record this execution plan.

## Ordered Implementation Checklist
1. Create `.github/ISSUE_TEMPLATE/`.
2. Write README using only actual repository commands and current skill behavior.
3. Add MIT license with the public `cj-vana` holder identity.
4. Add contributor, security, support, and code of conduct files with concise GitHub-first guidance.
5. Add issue and PR templates with repeated warnings not to post secrets, raw analytics/search exports, customer data, or credentials.
6. Verify public docs reference `scripts/install.sh`, `scripts/validate.sh`, user-level install behavior, and privacy/safety constraints accurately.
7. Run `scripts/validate.sh` and a lightweight docs presence/content check.
8. Stage only Step 3 docs/templates/plan for review.
9. Request Forge reviewer approval for staged Step 3 changes.

## Interfaces and Data Contracts
- README install command uses `scripts/install.sh`; validation uses `scripts/validate.sh`.
- Docs describe install target `${CLAUDE_SKILLS_DIR:-$HOME/.claude/skills}/seo-aeo` and dry-run behavior.
- Public docs must not promise rankings, AI citations, traffic gains, or live crawl behavior.
- Issue templates may allow attachments but must warn against secrets/raw private exports.

## Verification Plan
- Automated: `test -f README.md && test -f LICENSE && test -f CONTRIBUTING.md && test -f SECURITY.md && test -f SUPPORT.md`
- Automated: Python content check that README, CONTRIBUTING, SECURITY, and PR template include the expected validation or reporting guidance.
- Canonical: `scripts/validate.sh`
- Manual: read README cold for install accuracy, safety warnings, and no overpromising.

## Stop Conditions
- Pause if public docs would require creating, pushing, or configuring a GitHub repository.
- Pause if docs would need a support/security URL that has not been created yet.
- Pause if docs would require changing skill behavior or install scripts beyond Step 3 scope.
