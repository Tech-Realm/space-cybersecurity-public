# cybersecurity-toolkit

**Saves:** Looking for and vetting 6 separate small packs: one install, one set of checks.
**Insight:** Each tool is small on its own; together, with fixtures and checks, they cover the routine cybersecurity (defensive, own machines) jobs an agent otherwise rewrites each time.

This pack merges 6 earlier single-purpose packs. Nothing was rewritten: each tool keeps its own folder, spec, code, fixture and check.

## Goal

Pick the tool for the job, read its own spec, run it from its folder.

## Tools

| Tool | What it does | Spec |
|---|---|---|
| `file-permission-audit` | Find world-writable files and readable private keys/secrets files under a directory we own | `tools/file-permission-audit/spec/SPEC.md` |
| `localhost-open-ports` | List which TCP ports are listening on this machine's loopback and flag ones not on an allow-list | `tools/localhost-open-ports/spec/SPEC.md` |
| `macos-hardening-readonly` | Report this Mac's core security settings (FileVault, firewall, Gatekeeper, SIP, auto-updates) read-only | `tools/macos-hardening-readonly/spec/SPEC.md` |
| `password-policy-check` | Check a password policy config against NIST SP 800-63B and get the gaps listed | `tools/password-policy-check/spec/SPEC.md` |
| `sshd-config-audit` | Audit an sshd_config for weak settings and get a pass/warn list with the fix for each | `tools/sshd-config-audit/spec/SPEC.md` |
| `tls-config-check` | Check our own TLS server's protocol, cipher and certificate expiry and get a pass/fail report | `tools/tls-config-check/spec/SPEC.md` |

## Routes (free first)

1. `local` (free): `cd tools/<tool>` and run the command in that tool's spec.

## Steps

1. Find the tool in the table.
2. `cd tools/<tool>` and follow `spec/SPEC.md` there (commands are written relative to that folder).
3. `lp pack check` on this pack runs every tool's check.

## Edge cases

- Each tool states its own limits in its spec.
- The old pack ids are archived, not deleted: `archive-2026-12/<tool>` holds the original pack.

## Don'ts

- Don't treat a tool's output as professional advice (legal, medical, engineering sign-off); they are calculators and checkers.

## Evidence

Every tool's original check runs unchanged from its folder; see `outcome/checks.yaml`.
