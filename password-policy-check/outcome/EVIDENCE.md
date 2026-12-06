# Evidence: password-policy-check

Recorded by `lp pack check` in the TechRealm sandbox (lp 1.0.7). Re-run it yourself: `logicpacks pack check password-policy-check`.

## Checks

```yaml
checks:
  - name: nist-passes
    run: "python3 code/policy_check.py outcome/fixtures/nist.json"
    expect_stdout: "gaps=0"
  - name: legacy-gaps
    run: "python3 code/policy_check.py outcome/fixtures/legacy.json; test $? -eq 1"
    expect_regex: "^gaps=5"
rubric:
  - "The output answers the goal for a real input, not just the fixture."
```

## Version 1.0.0: 9 of 9 recorded runs passed

| when | route | inputs | env | result | secs |
|---|---|---|---|---|---|
| 2026-12-04T00:13:42 | local-python | default | darwin-a8f040c2 | PASS | 0.08 |
| 2026-12-04T00:20:58 | local-python | default | darwin-a8f040c2 | PASS | 0.09 |
| 2026-12-04T10:11:02 | local-python | default | darwin-a8f040c2 | PASS | 0.1 |
| 2026-12-04T17:56:16 | local-python | default | darwin-a8f040c2 | PASS | 0.23 |
| 2026-12-04T17:56:16 | local-python | default | darwin-a8f040c2 | PASS | 0.15 |
| 2026-12-04T17:56:16 | local-python | default | darwin-a8f040c2 | PASS | 0.23 |
| 2026-12-04T18:08:00 | local-python | default | darwin-a8f040c2 | PASS | 0.21 |
| 2026-12-04T18:08:00 | local-python | default | darwin-a8f040c2 | PASS | 0.13 |
| 2026-12-04T18:08:01 | local-python | default | darwin-a8f040c2 | PASS | 0.13 |

## Inputs (fixtures)

- `outcome/fixtures/legacy.json`
- `outcome/fixtures/nist.json`

