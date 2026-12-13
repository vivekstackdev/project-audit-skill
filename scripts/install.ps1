# Install this skill into an agent skills directory by copying this repo.
# Usage: scripts\install.ps1 -Target <skills-dir> [-DryRun]
param(
  [Parameter(Mandatory = $true)][string]$Target,
  [switch]$DryRun
)

$ErrorActionPreference = "Stop"
$src = Split-Path -Parent $PSScriptRoot
$dest = Join-Path $Target "project-audit-skill"

Write-Host "Source:      $src"
Write-Host "Destination: $dest"
if ($DryRun) {
  Write-Host "DRY RUN: would copy the skill directory (excluding .git, node_modules) to the destination."
  return
}

if (Test-Path $dest) {
  Write-Error "Destination already exists: $dest - remove or rename it first; the installer never overwrites existing skills."
}

New-Item -ItemType Directory -Force -Path $Target | Out-Null
robocopy $src $dest /E /XD .git node_modules .next /NFL /NDL /NJH /NJS | Out-Null
if ($LASTEXITCODE -ge 8) { throw "Copy failed with robocopy exit code $LASTEXITCODE" }
Write-Host "Installed. Restart/refresh your agent so it discovers the skill."
