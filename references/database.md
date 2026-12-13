# Database Audit

## Schema and integrity

- Tables have primary keys, sensible unique constraints and foreign keys or documented equivalent integrity.
- Money, timestamps and enums use correct types (integer minor units for money, timestamptz for times).
- NOT NULL matches reality; optional fields that carry business meaning (expiry, provider ids) are modeled explicitly.
- Tenancy columns (workspace/owner) are present on every tenant-owned row and indexed in leading position.
- No sensitive data stored in plaintext where a hash/encryption is expected (passwords, tokens, secrets).

## Query performance

- Every hot query (list pages, dashboards, workers) is index-backed; check for sequential scans on growing tables.
- N+1 patterns in handlers, loops issuing per-row queries, and unbounded `SELECT *` on large tables.
- Pagination on user-facing lists; no unbounded result sets.
- Connection pooling sized to the database; timeouts configured; connection leaks under load considered.

## Transactions and concurrency

- Multi-write operations (payment + entitlement, refund + reversal) are transactional.
- Unique constraints backstop idempotency claims; optimistic locking or advisory locks where races are possible.
- Migration safety: expand/contract pattern for live changes, backward-compatible rollout, rollback path.

## Growth, retention and recovery

- High-volume append tables (checks, events, logs) have a retention/archival or partitioning plan appropriate to actual volume — do not demand partitioning before volume justifies it.
- Retention jobs actually run (scheduler verified) and deletion covers rows, files, caches and backups within a stated window.
- Soft-delete/anonymization leaves no direct identifiers behind; retained financial rows are documented and access-controlled.
- **Backups are only real when a restore has been tested.** Record: backup target, encryption, retention, last successful restore test date and by whom. An untested backup is a finding, not a safeguard.
- Point-in-time recovery or equivalent where the business needs it; restore drill documented.

## Security

- Least-privilege database credentials, encrypted connections, no public database exposure.
- Row-level or application-level tenant isolation verified with cross-tenant tests.
- Query injection impossible by construction (parameterized queries everywhere, no string-built SQL with user input).
