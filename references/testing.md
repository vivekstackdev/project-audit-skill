# Testing & Verification

Use the existing technology stack, package manager and testing framework.

Run applicable checks:

- Type checking.
- Linting.
- Production builds.
- Unit and integration tests.
- End-to-end browser tests.
- Mobile application tests.
- Accessibility tests.
- Dependency and secret scanning.
- Security regression tests.
- SEO crawling and structured data validation.
- Performance measurements.

Record actual commands, results, failures and limitations.

Never mark unexecuted tests as passed.

## Coverage honesty

- A test suite that exists but is not wired into CI or a documented run command is a finding, not coverage.
- E2E coverage should target critical journeys: signup/verification, onboarding first value, core paid action, checkout/webhook in test mode, cancellation/refund, account deletion.
- Backend module tests are valuable, but they do not replace browser E2E for frontend journeys — and a backend-hosted Playwright script does not count as frontend E2E unless it runs against the built frontend.
- Documentation claiming "N/N tests passing" must point at a suite that exists in the repo today; stale claims are a finding.
- Prefer existing frameworks and patterns; do not add a second test runner without a clear reason.
- Flaky tests are quarantined with an issue and a fix date, never silently retried into green.

