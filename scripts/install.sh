#!/usr/bin/env bash
# Link the global rules and skills of this checkout into the Claude Code config directory.
#
#   scripts/install.sh            show what would change, change nothing
#   scripts/install.sh --apply    back up what is in the way, then link
#   scripts/install.sh --check    verify the links; exit 1 if anything drifted
#
# Each item gets its own link (global/rules.md -> CLAUDE.md, skills/<name> -> skills/<name>), so skills
# that do not come from this repository, and the app's skills/synced/ folder, stay untouched.
#
# Environment:
#   CLAUDE_CONFIG_DIR          config directory to install into (default: ~/.claude)
#   CLAUDE_CONFIG_BACKUP_DIR   where replaced files go (default: ~/.claude-config-backup); kept outside the
#                              config directory, whose backups/ folder Claude Code manages itself
#
# Written for bash 3.2 (the macOS default): no associative arrays, and empty arrays are guarded under set -u.
set -euo pipefail

usage() {
  sed -n '2,6s/^# \{0,1\}//p' "$0"
}

mode=plan
case "${1:-}" in
  "") ;;
  --apply) mode=apply ;;
  --check) mode=check ;;
  -h | --help) usage; exit 0 ;;
  *) usage >&2; exit 2 ;;
esac
if [ $# -gt 1 ]; then
  usage >&2
  exit 2
fi

repo_dir="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd -P)"
config_dir="${CLAUDE_CONFIG_DIR:-$HOME/.claude}"
backup_root="${CLAUDE_CONFIG_BACKUP_DIR:-$HOME/.claude-config-backup}"

# Print the canonical path a link points to, or nothing if its target does not exist. Lets a link written
# through another path to this checkout (e.g. a symlinked parent folder) still count as pointing here.
link_target() {
  local target dir
  target="$(readlink "$1")"
  case "$target" in
    /*) ;;
    *) target="$(dirname "$1")/$target" ;;
  esac
  if [ -d "$target" ]; then
    (cd -P "$target" 2>/dev/null && pwd -P)
  elif [ -e "$target" ]; then
    dir="$(cd -P "$(dirname "$target")" 2>/dev/null && pwd -P)" && printf '%s/%s\n' "$dir" "$(basename "$target")"
  fi
}

# Items to install: parallel arrays of source (in this checkout) and name (relative to the config dir).
sources=("$repo_dir/global/rules.md")
names=("CLAUDE.md")
for dir in "$repo_dir"/skills/*/; do
  [ -f "$dir/SKILL.md" ] || continue
  sources+=("${dir%/}")
  names+=("skills/$(basename "$dir")")
done

# Planned actions, filled by the classification below: "<action> <name>" per line.
actions=()
problems=0

note() {
  printf '  %-9s %s\n' "$1" "$2"
}

for i in "${!sources[@]}"; do
  src="${sources[$i]}"
  name="${names[$i]}"
  dest="$config_dir/$name"
  if [ -L "$dest" ]; then
    target="$(readlink "$dest")"
    if [ "$target" = "$src" ] || [ "$(link_target "$dest")" = "$src" ]; then
      note ok "$name"
    else
      note conflict "$name -> $target (a link to somewhere else; remove or relink it by hand)"
      problems=$((problems + 1))
    fi
  elif [ -e "$dest" ]; then
    if [ "$mode" = check ]; then
      note replaced "$name is no longer a link to this checkout"
      diff -ru "$src" "$dest" | sed 's/^/      /' || true
      problems=$((problems + 1))
    else
      note backup "$name (then link)"
      actions+=("backup $name")
    fi
  else
    if [ "$mode" = check ]; then
      note missing "$name"
      problems=$((problems + 1))
    else
      note link "$name"
      actions+=("link $name")
    fi
  fi
done

# Links into this checkout's skills/ whose skill is gone (removed or renamed in the repository).
for link in "$config_dir"/skills/*; do
  [ -L "$link" ] || continue
  target="$(readlink "$link")"
  case "$target" in
    "$repo_dir"/skills/*) ;;
    *) continue ;;
  esac
  [ -f "$target/SKILL.md" ] && continue
  name="skills/$(basename "$link")"
  if [ "$mode" = check ]; then
    note stale "$name -> $target (the skill is gone from this checkout)"
    problems=$((problems + 1))
  else
    note remove "$name (its skill is gone from this checkout)"
    actions+=("remove $name")
  fi
done

if [ "$mode" = check ]; then
  if [ "$problems" -gt 0 ]; then
    echo "$problems problem(s) in $config_dir. Run scripts/install.sh to see the fix."
    exit 1
  fi
  echo "All links in $config_dir point to $repo_dir."
  exit 0
fi

if [ "$problems" -gt 0 ]; then
  echo "Stopped: $problems conflict(s) above. Nothing was changed."
  exit 1
fi
if [ ${#actions[@]} -eq 0 ]; then
  echo "Nothing to do: $config_dir already links to $repo_dir."
  exit 0
fi
if [ "$mode" = plan ]; then
  echo "Run scripts/install.sh --apply to make these changes; replaced files go to $backup_root/<timestamp>/."
  exit 0
fi

source_of() {
  local i
  for i in "${!names[@]}"; do
    if [ "${names[$i]}" = "$1" ]; then
      printf '%s\n' "${sources[$i]}"
      return
    fi
  done
}

# A second run within the same second must not move files into the first run's backup.
stamp="$(date +%y%m%d-%H%M%S)"
backup_dir="$backup_root/$stamp"
n=1
while [ -e "$backup_dir" ]; do
  n=$((n + 1))
  backup_dir="$backup_root/$stamp-$n"
done

mkdir -p "$config_dir/skills"
backed_up=0
for action in "${actions[@]}"; do
  verb="${action%% *}"
  name="${action#* }"
  dest="$config_dir/$name"
  case "$verb" in
    backup)
      mkdir -p "$(dirname "$backup_dir/$name")"
      mv "$dest" "$backup_dir/$name"
      backed_up=1
      ln -s "$(source_of "$name")" "$dest"
      ;;
    link)
      ln -s "$(source_of "$name")" "$dest"
      ;;
    remove)
      rm "$dest"
      ;;
  esac
done

echo "Done."
if [ "$backed_up" -eq 1 ]; then
  echo "Replaced files are in $backup_dir."
fi
