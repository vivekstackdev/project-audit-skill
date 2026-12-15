# Changelog

All notable changes to this skill are documented here. Format based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/); versioning follows [Semantic Versioning](https://semver.org/).

## [Unreleased]

### Added

- `templates/project-context.md`: per-project memory template (stack, DB pooling/PgBouncer mode, read-replica status, Redis eviction policy, backups/restore tests, standing decisions). `SKILL.md` now instructs agents to read `docs/audit/PROJECT-CONTEXT.md` in the target project before discovery, so multi-project owners never re-explain context each session.

- Initial public release of `project-audit-skill` (formerly developed as `universal-project-audit-skill`).
- Modular audit references: project discovery, security, privacy & legal compliance, backend & API, database, business logic, frontend/UI/UX, accessibility, SEO/GEO/AEO, mobile/ASO, performance, testing, infrastructure, production readiness, tool selection, reporting, execution and progress tracking.
- Workflows: full, quick, security, pre-launch, fix-and-verify, regression.
- Machine-readable tool registry (`tools/registry.json`) with verified licenses for OWASP/gitleaks/osv-scanner/semgrep entries.
- Templates including a JSON findings schema and example.
- `scripts/validate.py`, install scripts and `doctor` scripts; unit tests with an intentionally flawed sample fixture.
- Per-agent integration notes (Claude Code, Codex, OpenCode, Cursor, GitHub Copilot, Gemini CLI) with honest compatibility status.
