#!/usr/bin/env bash
# Install Maharat skills into an agent skills directory.
# Usage: ./scripts/install.sh [target-dir]   (default: ~/.claude/skills)
set -euo pipefail
TARGET="${1:-$HOME/.claude/skills}"
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
mkdir -p "$TARGET"
for d in "$ROOT"/skills/*/; do
  name="$(basename "$d")"
  if [ -e "$TARGET/$name" ]; then mv "$TARGET/$name" "$TARGET/$name.bak.$(date +%s)"; echo "backed up existing $name"; fi
  cp -r "$d" "$TARGET/$name"
  echo "installed $name"
done
echo "Maharat skills installed to $TARGET"
