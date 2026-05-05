# Implementation Workflow

Use this only after the user has reviewed findings and explicitly asks for fixes or content changes in a target repo.

## Intake

Confirm the selected findings, target files/routes, acceptable risk, verification commands, and whether changes should be committed or left unstaged.

## Reference guidance

Use `reference/evidence-model.md`, `reference/technical-checks.md`, `reference/schema-guidance.md`, `reference/cwv-guidance.md`, `reference/aeo-and-llms.md`, and `reference/privacy-and-security.md` to keep fixes scoped to approved evidence.

## Patch plan

Before editing, create a scoped plan that includes:
- Finding IDs and evidence.
- Files/routes to inspect.
- Proposed code/content/schema/metadata changes.
- Expected output behavior.
- Verification steps.
- Rollback or stop conditions for risky SEO changes.

## Implementation rules

- Keep patches small and tied to approved findings.
- Do not change robots, canonicals, redirects, sitemap, schema, or generated metadata broadly without explicit approval.
- Do not add target repo dependencies for SEO tooling unless the user approves dependency changes.
- Prefer ephemeral tool runs for validation.

## Verification

Run relevant tests, builds, static checks, route checks, schema validation commands, or browser checks. For frontend-visible changes, use the site in a browser before claiming completion when possible.

## Outputs

Use `templates/implementation-handoff.md` before editing. After implementation, summarize changed files, verification, remaining risk, and any follow-up findings.

## Stop conditions

Pause if implementation would affect unrelated routes, requires production credentials, changes public crawler policy, or conflicts with the approved finding scope.
