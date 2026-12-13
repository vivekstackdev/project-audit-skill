# Workflow: Quick Audit

Goal: critical, obvious risks only — not a full assessment. Say so in the report.

1. Discovery (abbreviated): stack, live URL if any, existing tracker/reports.
2. Check only: exposed secrets, auth/authorization flaws, dependency vulnerabilities (osv-scanner/gitleaks if present), broken critical journeys, missing legal pages for the data actually collected, payment/webhook verification, backup existence.
3. Run the project's existing test/build commands if cheap; otherwise mark not tested.
4. Output: P0/P1 findings only, launch verdict, and a list of modules explicitly not covered. Offer a full audit for the rest.
