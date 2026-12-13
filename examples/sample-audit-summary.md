# Example Audit Summary (sanitized fixture)

This example shows the output shape only. It was produced from the intentionally flawed fixture in `tests/fixtures/sample-web/` — not from a real product.

- **Mode:** quick audit (read-only)
- **Verdict:** NO-GO until SEC-001 is fixed
- **Coverage:** security (code pass), privacy (code pass); runtime/database/mobile not tested — marked as such, not implied.

| ID | Severity | Status | Finding | Fix |
|---|---|---|---|---|
| SEC-001 | critical | verified | SQL injection in `src/app.js` (query built by concatenation) | Parameterized queries + regression test |
| SEC-002 | high | verified | Hard-coded example credential in fixture code | Remove secret; load from env; rotate if real |
| PRIV-001 | medium | potential | Analytics identifier stored in localStorage without matching disclosure | Update privacy disclosure from data inventory; legal review |

Machine-readable findings follow `templates/findings.example.json`. Full reports must include evidence (file/line/reproduction), root cause, impact, standard reference and verification steps for every finding.
