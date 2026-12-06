# Audit an sshd_config for weak settings and get a pass/warn list with the fix for each

## Goal

A read-only report on our own sshd_config: root login, password auth, empty passwords, X11 forwarding, MaxAuthTries, weak ciphers/MACs/KEX, each with the recommended value.

Verified by: A hardened fixture scores 0 findings; a weak fixture reports the 6 expected findings.

## Steps

1. Copy your server's /etc/ssh/sshd_config (or run on the server itself, read-only).
2. Run `python3 code/sshd_audit.py /etc/ssh/sshd_config`.
3. Apply fixes in a test session first; keep one root shell open while reloading sshd.
4. Validate with `sshd -t` before reload.

## Edge cases

- Match blocks can override global values; findings inside Match are reported with the block name.
- Include directives are not followed; audit the included files too.
- Defaults apply when a keyword is absent (e.g. PermitRootLogin defaults to prohibit-password).

## Don'ts

- Never point this at machines, hosts or networks we do not own or are not authorised to audit.
- Don't change settings automatically; report, then a human applies fixes.
- Don't disable password auth before a working key login is confirmed.
