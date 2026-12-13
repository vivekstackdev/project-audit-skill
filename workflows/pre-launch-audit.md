# Workflow: Pre-Launch Audit

1. Start from the existing tracker/reports; do not redo verified work.
2. Run production-readiness gates in `references/production-readiness.md`: security, reliability (including queue durability and a tested restore), billing lifecycle, product honesty (advertised vs built), legal/privacy reachability, verification (tests actually run, clean production build).
3. Exercise critical journeys end-to-end in a test/staging environment: signup → verification → first value → paid action (provider test mode) → cancellation/refund → account/data deletion.
4. Verify live URLs signed-out: legal pages, deletion page, status/help pages; check for legacy branding in checkout and emails.
5. Deliver GO / CONDITIONAL GO / NO-GO with each gate marked evidenced/partial/missing/not-applicable and the evidence used.
