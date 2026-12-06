# Evidence: tls-config-check

Recorded by `lp pack check` in the TechRealm sandbox (lp 1.0.7). Re-run it yourself: `logicpacks pack check tls-config-check`.

## Checks

```yaml
checks:
  - name: selftest-local-server
    run: "python3 code/tls_check.py --selftest"
    expect_regex: "protocol=TLSv1\\.3 .*days_left=(29|30) self_signed=yes"
  - name: refuses-third-party
    run: "python3 code/tls_check.py example.com:443 2>&1; true"
    expect_regex: "refused: loopback only"
rubric:
  - "The output answers the goal for a real input, not just the fixture."
```

## Version 1.0.0: 9 of 9 recorded runs passed

| when | route | inputs | env | result | secs |
|---|---|---|---|---|---|
| 2026-12-04T00:13:43 | local-python | default | darwin-a8f040c2 | PASS | 0.26 |
| 2026-12-04T00:20:58 | local-python | default | darwin-a8f040c2 | PASS | 0.3 |
| 2026-12-04T10:11:03 | local-python | default | darwin-a8f040c2 | PASS | 0.28 |
| 2026-12-04T17:56:18 | local-python | default | darwin-a8f040c2 | PASS | 0.75 |
| 2026-12-04T17:56:18 | local-python | default | darwin-a8f040c2 | PASS | 0.35 |
| 2026-12-04T17:56:19 | local-python | default | darwin-a8f040c2 | PASS | 0.35 |
| 2026-12-04T18:08:01 | local-python | default | darwin-a8f040c2 | PASS | 0.34 |
| 2026-12-04T18:08:01 | local-python | default | darwin-a8f040c2 | PASS | 0.24 |
| 2026-12-04T18:08:02 | local-python | default | darwin-a8f040c2 | PASS | 0.25 |

