#!/usr/bin/env bash
# Report which external tools are available locally. Installs nothing.
set -u

check() {
  local name="$1"; shift
  if command -v "$name" >/dev/null 2>&1; then
    printf "FOUND   %s (%s)\n" "$name" "$($name --version 2>/dev/null | head -n1 || true)"
  else
    printf "MISSING %s\n" "$name"
  fi
}

echo "project-audit-skill doctor"
echo "Skill root: $(cd "$(dirname "$0")/.." && pwd)"
echo
check git
check python3 || check python
check node
check gh
check rg
check semgrep
check gitleaks
check osv-scanner
echo
echo "Missing tools are not errors: the skill falls back to manual checks (see tools/registry.json)."
