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

require_text ".claude/skills/seo-aeo/SKILL.md" "analysis-first"
require_text ".claude/skills/seo-aeo/SKILL.md" "Ask before"
require_text ".claude/skills/seo-aeo/SKILL.md" "Never invent metrics"
require_text ".claude/skills/seo-aeo/SKILL.md" "sensitive analytics or commercial data"
require_text ".claude/skills/seo-aeo/SKILL.md" ".seo-aeo/runs"

bash -n scripts/install.sh scripts/uninstall.sh scripts/validate.sh
python3 -m unittest tests/test_profile_csv.py tests/test_repo_inventory.py tests/test_install_scripts.py
node --test tests/test_external_tools.mjs
python3 .claude/skills/seo-aeo/scripts/profile_csv.py tests/fixtures/gsc_queries.csv --json >/dev/null
python3 .claude/skills/seo-aeo/scripts/repo_inventory.py . --json >/dev/null
node .claude/skills/seo-aeo/scripts/external_tools.mjs list >/dev/null

printf 'Validation passed.\n'
