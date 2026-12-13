# Backend & API Audit

Audit the server contract, not just the happy path. Business rules must be enforced by the backend; frontend-only enforcement is a finding.

## API contract and validation

- Every route validates input with a schema (types, ranges, enums, unknown-field handling).
- Authentication and authorization on every non-public route; authorization is per-object (no IDOR/BOLA), not only per-route.
- Consistent error format, status codes and error payloads; no stack traces or internal details in responses.
- Pagination, filtering, sorting and search are bounded (max page size, cursor vs offset abuse).
- Resource ownership is always scoped (for example by workspace/tenant/user); cross-tenant access tests exist.

## Business logic correctness

- State machines (payment, subscription, job, order, incident) have legal transitions only; invalid transitions are rejected and tested.
- Money/entitlement math is integer-safe (minor units), rounding is defined, and discounts/taxes are computed server-side.
- Usage limits, quotas and entitlements are checked atomically at the point of consumption, not only displayed.
- Race conditions: simultaneous spend/refund, duplicate webhook delivery, double-submit forms. Look for advisory locks, unique constraints, idempotency keys and compare-and-swap/version fields.
- Idempotency for payment/order creation and webhook processing (dedupe table or unique provider event id).
- Webhook signature verification on the raw body, replay tolerance, and reconciliation jobs for missed events.

## Jobs, queues and reliability

- Queue durability: broker eviction policy must not silently drop jobs (for Redis/BullMQ use `noeviction`); dead-letter handling exists and is reviewable.
- Retries are bounded with backoff; non-retryable errors fail visibly.
- Scheduled jobs (scheduler/heartbeat) are monitored; missed runs alert instead of silently skipping.
- Graceful shutdown drains in-flight work; workers are idempotent so re-execution is safe.
- Fairness/abuse limits per tenant so one customer cannot starve others.

## Observability and operability

- Structured logs with sensitive fields redacted (tokens, passwords, health/content by default where not needed).
- Health/readiness endpoints distinguish liveness from dependency health.
- Metrics for queue lag, job failures, API latency and error rates; alert thresholds defined.
- Admin/operator surfaces to inspect and retry failed jobs, payments and notifications.

## Documentation honesty

- Documented endpoints exist; advertised API access without routes is a launch blocker (implement it or stop advertising it).
- Checkout, email and settings copy matches actual provider behaviour (for example: one-time order vs recurring mandate must not be described as auto-renewing).
