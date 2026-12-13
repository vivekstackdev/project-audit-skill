# Tool Installation Guide

Tools are **never installed automatically** by this skill. Install only what an approved audit plan needs, preferably through the target project's own commands and lockfiles.

## Principles

- Inspect every install script and pin versions in the target project (lockfile/CI), not in this registry.
- Prefer project-native tools first (`npm audit`, the project's test runner, its linter).
- Run scanners locally; do not upload source code or findings to hosted services without the owner's explicit authorization.
- Credentials (Search Console, Play Console, App Store Connect) are configured by the owner in their own environment — never paste them into chat, prompts or reports.

## Common installs (verify current upstream instructions before running)

| Tool | Typical install | Notes |
|---|---|---|
| gitleaks | Binary from its GitHub releases, or package manager | Run against repo and history before publication |
| osv-scanner | Binary from releases, or `go install` | Can work offline with a local OSV database snapshot |
| semgrep | `pip install semgrep` or official container | Use local/open rulesets to avoid uploads |
| lighthouse | `npm i -g lighthouse` or via npx | Lab audits only; field data needs CrUX/Search Console access |
| axe-core | `npm i axe-core` in the target project | Run in the project's own browser tests |
| Chrome DevTools MCP / Playwright MCP | Follow upstream MCP setup for your agent | Configure least-privilege, local-only where possible |

## MCP servers

MCP servers are configured per agent (see `integrations/`). Grant the minimum filesystem/network access the audit needs, prefer read-only/local modes for audit work, and review each server's instructions before first use.

## When a tool cannot be installed

Record it as a limitation, use the registry `fallback`, and mark affected checks **not tested**. Never fabricate a scan result.
