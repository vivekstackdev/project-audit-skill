# Production Readiness & Launch Gates

Use this module in launch/pre-launch mode. A project is launch-ready only when every applicable gate below is evidenced — code presence is not evidence.

## Security gate

- SSRF protection verified on every user-supplied URL fetch (private/reserved ranges blocked, redirects re-validated, DNS answers pinned or equivalent), with controlled tests.
- Authentication, session, token and permission model reviewed; cross-tenant/object access tests pass.
- Secrets out of source and history; dependency and secret scanning run; findings triaged.
- Security headers, CORS and cookie flags correct for the deployment.

## Reliability gate

- Queue/cache durability configured correctly for the workload (for BullMQ on Redis: `noeviction`), verified on the actual instance, not only in docs.
- Backup exists **and a restore was performed and timed**; recovery runbook written.
- Health checks, scheduler heartbeat and queue-lag alerting live; failed-job review path exists.
- Failure modes tested: provider timeout, duplicate webhook, worker restart mid-job, database reconnect.

## Billing gate (where payments exist)

- Payment lifecycle tested end-to-end in the provider's test mode: checkout, capture, failure, refund, dispute/chargeback, renewal, cancellation, duplicate/out-of-order events.
- Entitlements granted exactly once per paid event; downgrades pause rather than delete customer data where promised.
- Invoices/tax documents match the seller's actual registration status (for example GST invoice only when registered/applicable); config defaults must not silently misrepresent tax status.
- Refund initiation path exists (manual dashboard process at minimum) and is documented; webhook reversal alone is not a refund flow.
- Copy (checkout, emails, settings) matches the real payment model — one-time vs recurring, branding, support address.

## Product honesty gate

- Every advertised feature exists and works, or is clearly marked coming soon: public APIs, custom domains, integrations, plan limits.
- Pricing page, checkout and plan enforcement agree; limits stored in one place (database/config), never hardcoded drift.
- Legacy branding removed from user-visible surfaces (checkout, emails, docs, settings).

## Legal/privacy gate

- Legal pages reachable signed-out, linked where users need them, and consistent with actual data collection and processors.
- Consent/age acceptance enforced by the backend with a versioned record.
- Account/data deletion works fully (in-app and web request), with retention exceptions stated honestly.
- Test access for reviewers (store review, audits) bypasses no security boundary and contains no real customer data.

## Verification gate

- Unit/integration tests pass; critical user journeys have end-to-end coverage that actually runs in CI or a documented local run.
- Production build passes from a clean checkout; environment template matches required variables.
- Rollback procedure exists and was rehearsed or at least dry-run.

## Go / Conditional Go / No-Go

Return **NO-GO** if any applicable P0 gate is unevidenced. **CONDITIONAL GO** only when remaining gaps are explicitly accepted by the owner with a dated remediation plan. List every gate as: evidenced / partial / missing / not applicable, with the evidence used.
