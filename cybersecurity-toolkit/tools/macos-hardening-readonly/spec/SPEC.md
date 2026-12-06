# Report this Mac's core security settings (FileVault, firewall, Gatekeeper, SIP, auto-updates) read-only

## Goal

A one-screen read-only status of our own Mac's FileVault, application firewall, Gatekeeper, System Integrity Protection and automatic security updates, with the fix for anything off.

Verified by: Parser test on captured fixture outputs gives the expected ON/OFF lines; a live run on this Mac completes without sudo and without changing anything.

## Steps

1. Run `python3 code/mac_audit.py` (no sudo needed).
2. Turn on anything OFF in System Settings > Privacy & Security / Network > Firewall.
3. Re-run to confirm.

## Edge cases

- Managed (MDM) Macs may report settings enforced by profile.
- csrutil cannot be changed from normal macOS; it needs Recovery, so only report it.

## Don'ts

- Never point this at machines, hosts or networks we do not own or are not authorised to audit.
- Don't change settings automatically; report, then a human applies fixes.
- Never run the enable/disable variants of these tools from this pack.
