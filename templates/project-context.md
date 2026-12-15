# Project Context — <project name>

> Fill this once per project (suggested location: `docs/audit/PROJECT-CONTEXT.md` in the target project).
> The audit skill reads this file before discovery, so you never re-explain the project in every session.
> **Never write secret values here** — only variable names and where they are managed.
> Delete the guidance notes (in italics) when filling real values.

## Basics

- Project / live URLs:
- Platforms: web / Android / iOS / API / admin (list what exists)
- Business model: free / subscription / one-time / services / marketplace…
- Owner type & jurisdiction: individual developer / company, country
- Target users:

## Stack

- Frontend:
- Backend / API:
- Database:
- Queue / cache:
- Storage (files/images):
- Hosting / deployment:

## Infrastructure decisions (the part agents usually guess wrong)

- **Database pooling:** e.g. PostgreSQL via PgBouncer — mode (transaction / session / statement), pool size, who connects directly vs through the pooler. *Note any ORM/provider settings that require session mode (prepared statements, advisory locks, listen/notify).*
- **Read replica:** none / planned / active — endpoint type (internal / external managed), accepted replication lag, and which reads must NOT use the replica (read-your-writes paths like just-paid, just-updated).
- **Redis/cache role:** queues (BullMQ etc.) / cache / sessions / rate limiting. Eviction policy required (queues ⇒ `noeviction`), persistence on/off.
- **Backups:** target (e.g. object storage), schedule, retention days, encryption, **last restore test date and result**.
- **Background jobs:** scheduler location, heartbeat/monitoring, dead-letter handling.
- **Secrets:** where managed (env files, secret manager, CI secrets) — names only, never values.

## Integrations & third parties

- Payments:
- Email / SMS / WhatsApp / chat:
- AI providers (if any):
- Analytics / tracking (or explicitly: none):

## Known decisions & constraints

- Decisions already made that audits must respect (example format, write yours): _"Android billing via Razorpay only, accepted risk, kill-switch flag exists"_ — keep entries dated and short.
- Explicitly out of scope for audits (example: _"iOS not launched yet"_):

## Audit preferences

- Default mode: full / quick / launch…
- Report location in this repo:
- Progress tracker location:
- Anything the owner wants checked every time (example: _"always verify Redis eviction and the last restore test"_):
