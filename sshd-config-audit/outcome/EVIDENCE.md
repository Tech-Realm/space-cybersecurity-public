# Evidence: sshd-config-audit

Recorded by `lp pack check` in the TechRealm sandbox (lp 1.0.7). Re-run it yourself: `logicpacks pack check sshd-config-audit`.

## Checks

```yaml
checks:
  - name: hardened-clean
    run: "python3 code/sshd_audit.py outcome/fixtures/hardened_sshd_config"
    expect_stdout: "findings=0"
  - name: weak-flagged
    run: "python3 code/sshd_audit.py outcome/fixtures/weak_sshd_config; test $? -eq 1"
    expect_regex: "findings=7[\\s\\S]*permitrootlogin=yes[\\s\\S]*ciphers has weak: aes128-cbc[\\s\\S]*Match User deploy"
rubric:
  - "The output answers the goal for a real input, not just the fixture."
```

## Version 1.0.0: 9 of 9 recorded runs passed

| when | route | inputs | env | result | secs |
|---|---|---|---|---|---|
| 2026-12-04T00:13:42 | local-python | default | darwin-a8f040c2 | PASS | 0.09 |
| 2026-12-04T00:20:58 | local-python | default | darwin-a8f040c2 | PASS | 0.07 |
| 2026-12-04T10:11:02 | local-python | default | darwin-a8f040c2 | PASS | 0.08 |
| 2026-12-04T17:56:16 | local-python | default | darwin-a8f040c2 | PASS | 0.1 |
| 2026-12-04T17:56:16 | local-python | default | darwin-a8f040c2 | PASS | 0.16 |
| 2026-12-04T17:56:16 | local-python | default | darwin-a8f040c2 | PASS | 0.17 |
| 2026-12-04T18:08:01 | local-python | default | darwin-a8f040c2 | PASS | 0.13 |
| 2026-12-04T18:08:01 | local-python | default | darwin-a8f040c2 | PASS | 0.09 |
| 2026-12-04T18:08:01 | local-python | default | darwin-a8f040c2 | PASS | 0.09 |

## Inputs (fixtures)

- `outcome/fixtures/hardened_sshd_config`
- `outcome/fixtures/weak_sshd_config`

