# Workflow: Full Audit

1. Discovery: read repo instructions, git status/history, existing audit reports and tracker. Identify platforms, live URLs, business model, jurisdiction. Record baseline revision. → `references/project-discovery.md`, `references/progress-tracking.md`
2. Module selection: pick every applicable module; note deferred/not-applicable with reasons.
3. For each module, in order: project discovery → security → privacy/compliance → backend & API → database → business logic → frontend/UI/UX + accessibility → SEO/GEO/AEO (public web) → mobile/ASO (apps) → performance → testing → infrastructure/production readiness.
4. Run applicable checks from existing project tooling first; use registry tools only where installed/authorized. Record commands and outputs.
5. Normalize findings (dedupe across tools), assign severity/confidence/status, and write the report from `templates/audit-report.md` plus machine-readable `templates/findings.example.json` format.
6. End with launch verdict (GO / CONDITIONAL GO / NO-GO), limitations, and an approval request. No code changes in this workflow.
