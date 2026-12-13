# Workflow: Fix and Verify

Requires explicit approval naming the findings or scope to fix. Approval for one finding is not approval for the module.

1. Re-confirm each approved finding still exists at the current revision.
2. Implement the smallest root-cause fix, reusing existing architecture/components. No unrelated refactoring, redesign or feature additions.
3. Add or update tests that fail before and pass after the fix where practical.
4. Run targeted tests, then the broader suite and production build. Compare before/after where measurable.
5. Update finding status: fixed-pending-verification → fixed-verified (with evidence) or partially-fixed (with what remains). Never mark fixed on code presence alone.
6. No deploys, real payments, customer notifications or publishing without separate explicit authorization.
