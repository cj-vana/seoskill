#!/usr/bin/env bash
set -euo pipefail

script_dir="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)"
repo_root="$(cd -- "$script_dir/.." && pwd)"
cd "$repo_root"

require_file() {
  local path="$1"
  [[ -f "$path" ]] || {
    printf 'Missing required file: %s\n' "$path" >&2
    exit 1
  }
}

require_text() {
  local path="$1"
  local text="$2"
  grep -Fq -- "$text" "$path" || {
    printf 'Missing required text in %s: %s\n' "$path" "$text" >&2
    exit 1
  }
}

require_file ".claude/skills/seo-aeo/SKILL.md"
require_file ".claude/skills/seo-aeo/scripts/profile_csv.py"
require_file ".claude/skills/seo-aeo/scripts/repo_inventory.py"
require_file ".claude/skills/seo-aeo/scripts/external_tools.mjs"
require_file "tests/test_profile_csv.py"
require_file "tests/test_repo_inventory.py"
require_file "tests/test_external_tools.mjs"
require_file "README.md"
require_file "LICENSE"
require_file "CONTRIBUTING.md"
require_file "SECURITY.md"
require_file "SUPPORT.md"
require_file "CODE_OF_CONDUCT.md"
require_file ".github/PULL_REQUEST_TEMPLATE.md"
require_file ".github/ISSUE_TEMPLATE/bug_report.yml"
require_file ".github/ISSUE_TEMPLATE/feature_request.yml"
require_file ".github/ISSUE_TEMPLATE/config.yml"

require_text ".claude/skills/seo-aeo/SKILL.md" "analysis-first"
require_text ".claude/skills/seo-aeo/SKILL.md" "Ask before"
require_text ".claude/skills/seo-aeo/SKILL.md" "Never invent metrics"
require_text ".claude/skills/seo-aeo/SKILL.md" "sensitive analytics or commercial data"
require_text ".claude/skills/seo-aeo/SKILL.md" ".seo-aeo/runs"
require_text "README.md" "scripts/install.sh"
require_text "README.md" "scripts/validate.sh"
require_text "README.md" "cj-vana/seoskill"
require_text "README.md" "does not promise rankings"
require_text "CONTRIBUTING.md" "Do not include secrets"
require_text "SECURITY.md" "private vulnerability reporting"
require_text ".github/PULL_REQUEST_TEMPLATE.md" "scripts/validate.sh"
require_text ".github/ISSUE_TEMPLATE/bug_report.yml" "private analytics/search exports"
require_text ".github/ISSUE_TEMPLATE/feature_request.yml" "does not promise rankings"

for script in scripts/install.sh scripts/uninstall.sh scripts/validate.sh; do
  bash -n "$script"
done
python3 -m unittest tests/test_profile_csv.py tests/test_repo_inventory.py tests/test_install_scripts.py
node --test tests/test_external_tools.mjs
python3 .claude/skills/seo-aeo/scripts/profile_csv.py tests/fixtures/gsc_queries.csv --json >/dev/null
python3 .claude/skills/seo-aeo/scripts/repo_inventory.py . --json >/dev/null
node .claude/skills/seo-aeo/scripts/external_tools.mjs list >/dev/null

printf 'Validation passed.\n'
