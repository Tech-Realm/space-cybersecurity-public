# Evidence: file-permission-audit

Recorded by `lp pack check` in the TechRealm sandbox (lp 1.0.7). Re-run it yourself: `logicpacks pack check file-permission-audit`.

## Checks

```yaml
checks:
  - name: selftest-finds-3
    run: "python3 code/perm_audit.py --selftest"
    expect_regex: "WORLD-WRITABLE +0o777 open\\.sh[\\s\\S]*issues=3"
rubric:
  - "The output answers the goal for a real input, not just the fixture."
```

## Version 1.0.0: 9 of 9 recorded runs passed

| when | route | inputs | env | result | secs |
|---|---|---|---|---|---|
| 2026-12-04T00:13:41 | local-python | default | darwin-a8f040c2 | PASS | 0.07 |
| 2026-12-04T00:20:57 | local-python | default | darwin-a8f040c2 | PASS | 0.04 |
| 2026-12-04T10:11:02 | local-python | default | darwin-a8f040c2 | PASS | 0.04 |
| 2026-12-04T17:56:15 | local-python | default | darwin-a8f040c2 | PASS | 0.12 |
| 2026-12-04T17:56:15 | local-python | default | darwin-a8f040c2 | PASS | 0.08 |
| 2026-12-04T17:56:15 | local-python | default | darwin-a8f040c2 | PASS | 0.09 |
| 2026-12-04T18:08:00 | local-python | default | darwin-a8f040c2 | PASS | 0.06 |
| 2026-12-04T18:08:00 | local-python | default | darwin-a8f040c2 | PASS | 0.07 |
| 2026-12-04T18:08:00 | local-python | default | darwin-a8f040c2 | PASS | 0.13 |

