# Report which external tools are available locally. Installs nothing.
$ErrorActionPreference = "Continue"

function Check-Tool([string]$Name) {
  $cmd = Get-Command $Name -ErrorAction SilentlyContinue
  if ($cmd) {
    $ver = (& $Name --version 2>$null | Select-Object -First 1)
    Write-Host "FOUND   $Name ($ver)"
  } else {
    Write-Host "MISSING $Name"
  }
}

$root = Split-Path -Parent $PSScriptRoot
Write-Host "project-audit-skill doctor"
Write-Host "Skill root: $root"
Write-Host ""
Check-Tool git
if (-not (Get-Command python3 -ErrorAction SilentlyContinue)) { Check-Tool python } else { Check-Tool python3 }
Check-Tool node
Check-Tool gh
Check-Tool rg
Check-Tool semgrep
Check-Tool gitleaks
Check-Tool osv-scanner
Write-Host ""
Write-Host "Missing tools are not errors: the skill falls back to manual checks (see tools/registry.json)."
