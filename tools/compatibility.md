# Compatibility Status

Honest status as of the initial public release. "Manual" means the agent can follow `SKILL.md` and its relative references without native skill installation.

| Capability | Status | Notes |
|---|---|---|
| Canonical `SKILL.md` (Agent Skills-style frontmatter + progressive disclosure) | Supported by design | One canonical implementation; adapters only point at it |
| Claude Code | Manual + skill-directory install | Copy/symlink this repo's root into the skills directory your Claude version uses (commonly `~/.claude/skills/project-audit-skill`). Verify against your installed version. |
| OpenAI Codex | Manual + skill-directory install | Commonly `~/.agents/skills/project-audit-skill`; verify against your installed version. |
| OpenCode | Manual | Follow your OpenCode version's skill/command documentation for the skills location; otherwise ask the agent to read `SKILL.md` and referenced files directly. |
| Cursor | Manual | No native skill install claimed; open this repo alongside the target project or ask the agent to read `SKILL.md` first. |
| GitHub Copilot | Manual | Same manual method; no Copilot-specific packaging claimed. |
| Gemini CLI | Manual | Same manual method; no Gemini-specific packaging claimed. |
| Any other agent | Manual fallback | Read `SKILL.md`, then load only the reference files the selected workflow names. |

Tool compatibility (which scanners/MCP servers were exercised) is recorded per audit in the target project's report — this skill does not claim a tool ran successfully anywhere it was not actually run.
