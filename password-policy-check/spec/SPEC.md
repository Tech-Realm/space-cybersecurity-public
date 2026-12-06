# Check a password policy config against NIST SP 800-63B and get the gaps listed

## Goal

A gap list for our password policy (min length, max length, composition rules, forced rotation, breached-list screening, lockout/throttling, MFA) versus NIST SP 800-63B.

Verified by: A NIST-aligned fixture passes; a legacy policy fixture reports the 5 expected gaps.

## Steps

1. Write down the current policy as JSON (from the app settings or IdP).
2. Run `python3 code/policy_check.py policy.json`.
3. Fix gaps in the app/IdP config; re-run.

## Edge cases

- Admin accounts should have stricter rules (MFA required) than the baseline.

## Don'ts

- Never point this at machines, hosts or networks we do not own or are not authorised to audit.
- Don't change settings automatically; report, then a human applies fixes.
- Don't put real passwords or hashes in the input; it is a settings file only.
