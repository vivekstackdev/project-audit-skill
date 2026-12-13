#!/usr/bin/env bash
# Install this skill into an agent skills directory by copying this repo.
# Usage: scripts/install.sh <target-skills-dir> [--dry-run]
# Example: scripts/install.sh ~/.claude/skills
set -euo pipefail

TARGET="${1:-}"
DRY_RUN=0
if [ "${2:-}" = "--dry-run" ]; then DRY_RUN=1; fi
if [ -z "$TARGET" ]; then
  echo "Usage: $0 <target-skills-dir> [--dry-run]" >&2
  exit 2
fi

SRC="$(cd "$(dirname "$0")/.." && pwd)"
DEST="$TARGET/project-audit-skill"

echo "Source:      $SRC"
echo "Destination: $DEST"
if [ "$DRY_RUN" = "1" ]; then
  echo "DRY RUN: would copy the skill directory (excluding .git, node_modules) to the destination."
  exit 0
fi

mkdir -p "$TARGET"
if [ -e "$DEST" ]; then
  echo "Destination already exists: $DEST" >&2
  echo "Remove or rename it first; the installer never overwrites existing skills." >&2
  exit 1
fi

# Copy without VCS history or dependencies.
tar --exclude=.git --exclude=node_modules --exclude=.next -cf - -C "$(dirname "$SRC")" "$(basename "$SRC")" | tar -xf - -C "$TARGET"
echo "Installed. Restart/refresh your agent so it discovers the skill."
