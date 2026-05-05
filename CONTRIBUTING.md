# Contributing

Thanks for helping improve `seoskill`.

## Local setup

Use a recent macOS or Linux shell with Python 3 and Node.js available. The current project uses Python standard-library tests and Node's built-in test runner.

Validate the repository before submitting changes:

```bash
scripts/validate.sh
```

Focused checks:

```bash
python3 -m unittest tests/test_profile_csv.py tests/test_repo_inventory.py tests/test_install_scripts.py
node --test tests/test_external_tools.mjs
bash -n scripts/install.sh scripts/uninstall.sh scripts/validate.sh
```

## Development guidelines

- Keep `.claude/skills/seo-aeo/` as the canonical skill source.
- Keep the skill analysis-first and approval-gated for artifacts, external tools, source edits, PRs, issues, and publishing.
- Do not add live SEO crawls, paid-tool calls, third-party uploads, or hidden network behavior to validation or install paths.
- Do not promise rankings, traffic gains, AI Overview inclusion, or LLM citations.
- Add fixture-driven tests for behavior changes.
- Keep examples synthetic and minimal.

## Data safety

Do not include secrets, credentials, customer data, raw analytics exports, raw Search Console exports, proprietary crawler exports, or generated `.seo-aeo/runs` artifacts in issues, tests, docs, or pull requests.

If a bug requires data, create a small synthetic fixture that preserves the shape of the problem without exposing private values.

## Pull requests

Before opening a PR:

1. Run `scripts/validate.sh`.
2. Confirm README or workflow docs match any command or behavior changes.
3. Confirm install/uninstall changes only affect the exact `seo-aeo` skill target.
4. Confirm no generated caches, private exports, or `.seo-aeo/` artifacts are included.
