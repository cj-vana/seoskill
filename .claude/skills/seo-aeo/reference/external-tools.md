# External Tools Reference

## Use when
Use this when deciding whether to run or ingest Lighthouse, Unlighthouse, link checkers, crawler exports, or other optional SEO tooling.

## Inputs
- User approval for live crawls, external commands, URLs, and artifact writing.
- `external_tools.mjs list` and `external_tools.mjs plan` output.
- Provided outputs from crawler, Lighthouse, Unlighthouse, link checker, or similar tools.
- Target domain/staging URL and crawl scope.

## Checks
- Prefer ingesting user-provided exports before running live tools.
- Use `plan` before `run` to show the exact command and output directory.
- Confirm `--url`, `--out`, crawl scope, device, authentication limits, robots policy, and rate implications before execution.
- Keep tool execution ephemeral and avoid target dependency or lockfile mutation.
- Treat Lighthouse/Unlighthouse as lab diagnostics, link checkers as availability evidence, and crawler exports as crawl-scope evidence.
- Record tool version/command/date when outputs are used in evidence.
- Do not upload private URLs or exports to third-party services unless the user explicitly approves.

## Output fields
- `tool`
- `command_plan`
- `url`
- `scope`
- `output_dir`
- `mutates_target_dependencies`
- `approval_status`
- `evidence_path`
- `verification_needed`

## Do not
- Do not run `run --execute`, `npx`, crawlers, Lighthouse, or link checks without explicit approval.
- Do not assume a planned command has already been executed.
- Do not treat lab tool findings as production-wide field data.
- Do not modify `package.json`, lockfiles, CI, or project dependencies for optional SEO tools unless the user approves dependency changes.
