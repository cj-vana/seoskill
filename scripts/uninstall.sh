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
  printf 'uninstall.sh: %s\n' "$*" >&2
  exit 1
}

skills_dir="${CLAUDE_SKILLS_DIR:-$HOME/.claude/skills}"
target_dir="$skills_dir/seo-aeo"
target_name="$(basename -- "$target_dir")"
[[ "$target_name" == "seo-aeo" ]] || die "refusing to uninstall unexpected target: $target_dir"

log "Target: $target_dir"
if ((dry_run)); then
  log "Dry run: no files will be changed."
fi

if [[ ! -e "$target_dir" ]]; then
  log "seo-aeo is not installed at target."
  exit 0
fi

[[ -d "$target_dir" ]] || die "target exists but is not a directory: $target_dir"
run rm -rf "$target_dir"
if ((dry_run)); then
  log "Dry run complete: would remove seo-aeo skill from: $target_dir"
else
  log "Removed seo-aeo skill from: $target_dir"
fi
