# Workflow: Regression Audit

1. Load the previous report/tracker. List findings by ID and status.
2. Retest each previously fixed finding at the current revision (same reproduction steps where possible). Record pass/fail with evidence.
3. Run the project's test suite and a quick pass over areas touched since the last audit (git diff since baseline) for new regressions.
4. Check for status drift: fixed → reopened, partial → stalled, accepted-risk past its review date.
5. Produce an updated tracker and a short delta report: verified count, reopened count, new findings, remaining blockers. Do not repeat full-module audits unless the diff touches them.
