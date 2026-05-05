#!/usr/bin/env bash
set -euo pipefail

usage() {
  printf 'Usage: %s [--dry-run]\n' "$(basename "$0")"
}

dry_run=0
while (($#)); do
  case "$1" in
    --dry-run)
      dry_run=1
      ;;
    -h|--help)
      usage
      exit 0
      ;;
    *)
      printf 'Unsupported argument: %s\n' "$1" >&2
      usage >&2
      exit 2
      ;;
  esac
  shift
done

log() {
  printf '%s\n' "$*"
}

run() {
  log "$*"
  if ((dry_run == 0)); then
    "$@"
  fi
}

die() {
  printf 'install.sh: %s\n' "$*" >&2
  exit 1
}

script_dir="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)"
repo_root="$(cd -- "$script_dir/.." && pwd)"
source_dir="$repo_root/.claude/skills/seo-aeo"
skills_dir="${CLAUDE_SKILLS_DIR:-$HOME/.claude/skills}"
target_dir="$skills_dir/seo-aeo"

target_name="$(basename -- "$target_dir")"
[[ "$target_name" == "seo-aeo" ]] || die "refusing to install to unexpected target: $target_dir"
[[ -d "$source_dir" ]] || die "source skill directory not found: $source_dir"
[[ -f "$source_dir/SKILL.md" ]] || die "source skill SKILL.md not found: $source_dir/SKILL.md"

log "Source: $source_dir"
log "Target: $target_dir"
if ((dry_run)); then
  log "Dry run: no files will be changed."
fi

if [[ ! -d "$skills_dir" ]]; then
  run mkdir -p "$skills_dir"
fi

backup_dir=""
if [[ -e "$target_dir" ]]; then
  [[ -d "$target_dir" ]] || die "target exists but is not a directory: $target_dir"
  timestamp="$(date +%Y%m%d%H%M%S)"
  backup_dir="$skills_dir/seo-aeo.backup.$timestamp"
  suffix=0
  while [[ -e "$backup_dir" ]]; do
    suffix=$((suffix + 1))
    backup_dir="$skills_dir/seo-aeo.backup.$timestamp.$suffix"
  done
  run mv "$target_dir" "$backup_dir"
fi

run cp -R "$source_dir" "$target_dir"

if ((dry_run == 0)); then
  [[ -f "$target_dir/SKILL.md" ]] || die "install verification failed: $target_dir/SKILL.md missing"
fi

if [[ -n "$backup_dir" ]]; then
  log "Backup: $backup_dir"
fi
if ((dry_run)); then
  log "Dry run complete: would install seo-aeo skill at: $target_dir"
else
  log "Installed seo-aeo skill at: $target_dir"
fi
