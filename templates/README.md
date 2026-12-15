# Templates

Use these templates as needed; populate with real evidence only. Save project-specific outputs in the target project (for example `docs/audit/`), never inside this skill repository.

| Template | Purpose |
|---|---|
| `audit-report.md` | Human-readable audit report with verdict and findings table |
| `findings.example.json` | Machine-readable findings example matching `findings.schema.json` |
| `findings.schema.json` | JSON Schema for findings files |
| `remediation-plan.md` | Prioritized fix plan derived from findings |
| `verification-report.md` | Retest evidence after fixes (fix-and-verify / regression modes) |
| `launch-checklist.md` | Pre-launch gate checklist |
| `data-inventory.md` | Personal-data map used by the privacy module |
| `progress-tracker.md` | Resumable cross-session progress tracker |
| `project-context.md` | Per-project memory file (stack, DB pooling/replicas, Redis policy, backups, decisions) — copy to `docs/audit/PROJECT-CONTEXT.md` in the target project, fill once |

Rules for every output: no secrets, credentials, personal data or customer data; redact before sharing. Mark untested areas "not tested" instead of implying coverage.
