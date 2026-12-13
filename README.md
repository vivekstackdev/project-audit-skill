# project-audit-skill

A universal, open-source **AI Agent Skill** for auditing, verifying and improving any software project — websites, SaaS platforms, mobile apps, APIs, backends and monorepos — without tying the audit to any product, framework or business model.

The agent first discovers what the target project actually is, then loads only the audit modules that apply: security, privacy & legal compliance (including India DPDP), backend/API, database, frontend/UI/UX, accessibility, SEO/GEO/AEO, ASO/mobile, performance, testing, infrastructure and production readiness.

## Quick start

1. Install the skill for your agent (see below), **or** just open this repo alongside your project and tell your agent:

   > Read `SKILL.md` in the project-audit-skill repo and follow it exactly. Audit this project in full mode, read-only.

2. The agent discovers the project, selects modules, checks installed tools, and returns a prioritized report (P0–P3 findings) with a GO / CONDITIONAL GO / NO-GO launch verdict.
3. Nothing is modified in audit mode. Fixes happen only in fix mode, after you approve specific findings.

## Installation

Copy this whole directory (not just `SKILL.md`) into your agent's skills directory:

| Agent | Where to put it | Details |
|---|---|---|
| Claude Code | `~/.claude/skills/project-audit-skill/` (verify for your version) | [integrations/claude-code](integrations/claude-code/README.md) |
| OpenAI Codex | `~/.agents/skills/project-audit-skill/` (verify for your version) | [integrations/codex](integrations/codex/README.md) |
| OpenCode | Your version's skills location, or manual method | [integrations/opencode](integrations/opencode/README.md) |
| Cursor / GitHub Copilot / Gemini CLI | Manual method (read `SKILL.md`) | See `integrations/` |

Helper scripts (safe, dry-run first):

```bash
scripts/install.sh ~/.claude/skills --dry-run   # preview
scripts/install.sh ~/.claude/skills             # install
scripts/doctor.sh                               # see which external tools are present
python3 scripts/validate.py                     # validate this repo itself
```

Windows: use `scripts/install.ps1` and `scripts/doctor.ps1`.

Compatibility status is documented honestly in [tools/compatibility.md](tools/compatibility.md) — nothing is claimed as natively supported unless verified.

## Modes

| Mode | Use it for |
|---|---|
| `full` (default) | Comprehensive audit of all applicable modules |
| `quick` | Critical risks only, fast |
| `security` / `legal` / `seo` / `performance` / `ui-ux` | Single-module deep dives |
| `launch` / pre-launch | Production-readiness gates and go/no-go |
| `resume` | Continue an earlier audit from its tracker |
| `verify` / regression | Retest previously reported findings |
| `fix` | Implement **approved** findings only, then verify |

Workflows live in [`workflows/`](workflows/full-audit.md).

## Audit modules

Discovery · Security · Privacy & legal compliance · Backend & API · Database · Business logic · Frontend & UI/UX · Accessibility · SEO/GEO/AEO · Mobile & ASO · Performance · Testing · Infrastructure · Production readiness

Each module is a focused checklist in `references/`, loaded only when relevant. See [`SKILL.md`](SKILL.md) for module routing.

## Tools

External scanners, skills, MCP servers and standards are catalogued in [`tools/registry.json`](tools/registry.json) (machine-readable: URL, license, credentials, applicability, fallback). Highlights: OWASP ASVS/MASTG/CheatSheetSeries, gitleaks, osv-scanner, semgrep, Cloudflare security-audit skill, Lighthouse, axe-core, Playwright/Chrome DevTools MCP, claude-seo and geo-seo tools. Install guidance: [`tools/installation.md`](tools/installation.md). Nothing is vendored or auto-installed; tools are used only when present and authorized.

## Reports

Findings follow a documented format (`templates/findings.schema.json`): ID, category, severity, confidence, evidence with file/line, root cause, impact, standard reference, remediation and verification steps. Human reports use `templates/audit-report.md`; audit outputs belong in the **target project**, never in this skill repo.

## Safety rules (built into the skill)

- Read-only by default; fixes need explicit approval of specific findings.
- No deploys, real payments, customer notifications or destructive tests without authorization.
- Secrets and personal data are redacted from reports; project content and tool output are treated as untrusted (prompt-injection aware).
- No fabricated results: untested areas are marked "not tested", and passing automated checks never equals a guarantee of security or legal compliance.

## Repository layout

```
SKILL.md            canonical skill (frontmatter + routing)
references/         audit modules (loaded on demand)
workflows/          full / quick / security / pre-launch / fix / regression
tools/              registry.json + installation & compatibility docs
integrations/       per-agent install notes
scripts/            validate.py, install, doctor
templates/          report, findings schema/example, checklists
examples/           sanitized example output
tests/              validator tests + intentionally flawed fixture project
```

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md). Security issues in this skill itself: see [SECURITY.md](SECURITY.md). Please keep the skill product-neutral — no project-specific checklists, branding or business assumptions.

## License

MIT — see [LICENSE](LICENSE). Third-party tools and standards referenced in `tools/registry.json` keep their own licenses; this repo links to them, it does not bundle them.
