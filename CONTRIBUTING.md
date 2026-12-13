# Contributing

Contributions are welcome — especially new audit checks, verified tool entries, translations of module guidance where accurate, and compatibility notes backed by real testing.

## Ground rules

- **Keep it universal.** No product-specific branding, business models, niches or stack assumptions in `SKILL.md` or `references/`. If a check only applies sometimes, say when it applies.
- **Verify before claiming.** Tool entries need a working official URL and a checked license. Compatibility claims need evidence; otherwise mark them manual/unverified.
- **No vendored third-party content.** Link to upstream tools/skills/standards; respect their licenses and attribution. Do not copy entire external repositories into this one.
- **Evidence over scores.** Write checks that produce verifiable evidence; avoid arbitrary scoring schemes and guaranteed outcomes.
- **Safety first.** Nothing in this repo may instruct agents to exfiltrate data, deploy without approval, run destructive production tests, or handle secrets insecurely.

## Development

```bash
python3 scripts/validate.py                 # structure, links, registry, findings example, secret scan
python3 -m unittest discover -s tests -v    # validator tests + fixture expectations
bash scripts/install.sh /tmp/skills --dry-run
```

CI runs the same validation on every push and pull request. Add tests for any new validation logic.

## Pull requests

- One concern per PR where practical.
- Update `CHANGELOG.md` under Unreleased.
- Run `scripts/validate.py` and the test suite before submitting; paste the output in the PR description.
