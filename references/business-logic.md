# Functional & Business Logic Audit

Test all relevant implemented functionality:

- Navigation, links, buttons and forms.
- Authentication and account management.
- User onboarding and dashboards.
- Search, filters, sorting and pagination.
- Payments, subscriptions, refunds and cancellations.
- Usage limits, credits, quotas and entitlements.
- Notifications and external integrations.
- File uploads, downloads and exports.
- Admin functionality and permissions.
- Background jobs and scheduled tasks.
- Offline behavior and network recovery.
- Error handling and edge cases.

Identify broken functionality, disconnected UI, mock data, incomplete features, inconsistent states and undocumented limitations.

Verify that business rules are enforced by the backend, not only the frontend.

Do not assume a feature works simply because its code exists.

## Money and entitlement flows

- Trace one purchase end-to-end: checkout → provider webhook → entitlement grant → usage consumption → renewal/cancellation/refund → entitlement reversal.
- Test duplicate and out-of-order provider events; entitlement must be granted and reversed exactly once per event.
- Check upgrade/downgrade/cancel timing with the provider's actual model — a one-time order must never be described in copy as auto-renewing, and a subscription must have a real mandate lifecycle.
- Verify limit enforcement at consumption time (server-side counters), including trial caps and admin-granted add-ons.
- Refunds: initiation path exists (not only a webhook reversal), eligibility rules are unambiguous, and spend-then-refund races cannot create double benefit.
- Notifications: exactly the promised events, to the promised channels, with cost/quota guards where channels are metered.

