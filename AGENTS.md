# AGENTS.md — working on this repository

This repo IS the skill. Treat `SKILL.md` as the canonical entry point; keep it concise and push detail into `references/`.

## Rules for agents editing this repo

- Preserve product neutrality: no specific product, company, framework or business-model assumptions in the skill.
- Verify every external URL and license before adding it to `tools/registry.json`; never guess a repository URL.
- Never claim an agent/tool integration works unless it was actually tested; update `tools/compatibility.md` with evidence or mark it manual.
- Keep read-only-by-default safety semantics in `SKILL.md` and `references/execution.md`.
- Run `python3 scripts/validate.py` and `python3 -m unittest discover -s tests -v` before finishing any change.
- Scan for secrets before committing; never commit credentials, personal data or customer data.
- Update `CHANGELOG.md` (Unreleased section) for user-visible changes.
