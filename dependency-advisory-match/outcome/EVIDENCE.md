# Evidence: dependency-advisory-match

Recorded by `lp pack check` in the TechRealm sandbox (lp 1.0.7). Re-run it yourself: `logicpacks pack check dependency-advisory-match`.

## Checks

```yaml
checks:
  - name: one-vulnerable
    run: "python3 code/osv_match.py outcome/fixtures/requirements.txt outcome/fixtures/advisories | tr '\\n' ';'"
    expect_stdout: "VULNERABLE demolib==1.2.0 EXAMPLE-0001 fixed in 1.2.5;vulnerable=1;"
rubric:
  - "The output answers the goal for a real input, not just the fixture."
```

## Version 1.0.0: 9 of 9 recorded runs passed

| when | route | inputs | env | result | secs |
|---|---|---|---|---|---|
| 2026-12-04T00:13:41 | local-python | default | darwin-a8f040c2 | PASS | 0.04 |
| 2026-12-04T00:20:57 | local-python | default | darwin-a8f040c2 | PASS | 0.05 |
| 2026-12-04T10:11:02 | local-python | default | darwin-a8f040c2 | PASS | 0.04 |
| 2026-12-04T17:56:15 | local-python | default | darwin-a8f040c2 | PASS | 0.07 |
| 2026-12-04T17:56:15 | local-python | default | darwin-a8f040c2 | PASS | 0.1 |
| 2026-12-04T17:56:15 | local-python | default | darwin-a8f040c2 | PASS | 0.08 |
| 2026-12-04T18:08:00 | local-python | default | darwin-a8f040c2 | PASS | 0.06 |
| 2026-12-04T18:08:00 | local-python | default | darwin-a8f040c2 | PASS | 0.05 |
| 2026-12-04T18:08:00 | local-python | default | darwin-a8f040c2 | PASS | 0.14 |

## Inputs (fixtures)

- `outcome/fixtures/advisories`
- `outcome/fixtures/requirements.txt`

