# Evidence: macos-hardening-readonly

Recorded by `lp pack check` in the TechRealm sandbox (lp 1.0.7). Re-run it yourself: `logicpacks pack check macos-hardening-readonly`.

## Checks

```yaml
checks:
  - name: parse-fixture
    run: "python3 code/mac_audit.py --fixture outcome/fixtures/outputs.json"
    expect_regex: "filevault +ON[\\s\\S]*firewall +OFF[\\s\\S]*off=1"
  - name: live-readonly-run
    run: "uname -s | grep -q Darwin || { echo off=skip; exit 0; }; python3 code/mac_audit.py"
    expect_regex: "off=(\\d+|skip)"
rubric:
  - "The output answers the goal for a real input, not just the fixture."
```

## Version 1.0.0: 9 of 9 recorded runs passed

| when | route | inputs | env | result | secs |
|---|---|---|---|---|---|
| 2026-12-04T00:13:42 | local-python | default | darwin-a8f040c2 | PASS | 0.24 |
| 2026-12-04T00:20:57 | local-python | default | darwin-a8f040c2 | PASS | 0.21 |
| 2026-12-04T10:11:02 | local-python | default | darwin-a8f040c2 | PASS | 0.26 |
| 2026-12-04T17:56:16 | local-python | default | darwin-a8f040c2 | PASS | 0.57 |
| 2026-12-04T17:56:17 | local-python | default | darwin-a8f040c2 | PASS | 0.54 |
| 2026-12-04T17:56:17 | local-python | default | darwin-a8f040c2 | PASS | 0.75 |
| 2026-12-04T18:08:01 | local-python | default | darwin-a8f040c2 | PASS | 0.45 |
| 2026-12-04T18:08:01 | local-python | default | darwin-a8f040c2 | PASS | 0.26 |
| 2026-12-04T18:08:01 | local-python | default | darwin-a8f040c2 | PASS | 0.19 |

## Inputs (fixtures)

- `outcome/fixtures/outputs.json`

