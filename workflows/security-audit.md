# Workflow: Security Audit

1. Threat-model briefly from discovery: assets, actors, trust boundaries, tenancy.
2. Read `references/security.md`, then backend/database/mobile references as applicable.
3. Static pass: secret scanning (gitleaks), dependency scanning (osv-scanner), SAST rules (semgrep), config review (headers, CORS, cookies, TLS, queue/cache exposure).
4. Code pass: authn/authz, IDOR/BOLA, injection classes, SSRF, file upload, webhook verification, rate limiting, logging of sensitive data.
5. Only authorized, non-destructive dynamic checks, preferably local/staging. Never attack production.
6. Confirm each candidate finding in code before reporting; separate verified vulnerabilities from theoretical risk. No exploit details beyond what is needed to fix and verify.
