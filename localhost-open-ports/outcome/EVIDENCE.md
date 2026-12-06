# Evidence: localhost-open-ports

Recorded by `lp pack check` in the TechRealm sandbox (lp 1.0.7). Re-run it yourself: `logicpacks pack check localhost-open-ports`.

## Checks

```yaml
checks:
  - name: selftest-detects-listener
    run: "python3 code/ports.py --selftest"
    expect_regex: "selftest port found"
  - name: refuses-remote-host
    run: "python3 code/ports.py --host 192.0.2.1 2>&1; true"
    expect_regex: "refused: loopback only"
  - name: live-scan-runs
    run: "python3 code/ports.py --range 1-200"
    expect_regex: "listening=\\d+ unexpected=\\d+"
rubric:
  - "The output answers the goal for a real input, not just the fixture."
```

## Version 1.0.0: 10 of 10 recorded runs passed

| when | route | inputs | env | result | secs |
|---|---|---|---|---|---|
| 2026-12-04T00:13:42 | local-python | default | darwin-a8f040c2 | PASS | 0.27 |
| 2026-12-04T00:13:48 | local-python | default | darwin-a8f040c2 | PASS | 0.19 |
| 2026-12-04T00:20:57 | local-python | default | darwin-a8f040c2 | PASS | 0.16 |
| 2026-12-04T10:11:02 | local-python | default | darwin-a8f040c2 | PASS | 0.26 |
| 2026-12-04T17:56:16 | local-python | default | darwin-a8f040c2 | PASS | 0.45 |
| 2026-12-04T17:56:16 | local-python | default | darwin-a8f040c2 | PASS | 0.55 |
| 2026-12-04T17:56:17 | local-python | default | darwin-a8f040c2 | PASS | 0.65 |
| 2026-12-04T18:08:00 | local-python | default | darwin-a8f040c2 | PASS | 0.42 |
| 2026-12-04T18:08:01 | local-python | default | darwin-a8f040c2 | PASS | 0.33 |
| 2026-12-04T18:08:01 | local-python | default | darwin-a8f040c2 | PASS | 0.23 |

