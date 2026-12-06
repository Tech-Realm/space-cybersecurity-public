# Check our own TLS server's protocol, cipher and certificate expiry and get a pass/fail report

## Goal

A report for a TLS endpoint we run (default: a local test server): negotiated protocol (>= TLS 1.2), cipher, certificate subject/issuer, days to expiry, self-signed flag, legacy TLS 1.0/1.1 refused.

Verified by: Self-test generates a 30-day self-signed cert with openssl, serves it on 127.0.0.1, and the checker reports TLSv1.3, days_left 29-30 and self_signed=yes.

## Steps

1. Run `python3 code/tls_check.py --selftest` once to confirm the tool works here.
2. Run `python3 code/tls_check.py 127.0.0.1:8443` (or our own domain's server we operate, with --allow-own-host).
3. Renew certs with < 21 days left; disable TLS 1.0/1.1 in the server config.

## Edge cases

- SNI: pass --sni for name-based virtual hosts.
- Self-signed is expected for local test servers; it is a FAIL for public endpoints.

## Don'ts

- Never point this at machines, hosts or networks we do not own or are not authorised to audit.
- Don't change settings automatically; report, then a human applies fixes.
- Don't use this to probe third-party sites; for our public domains prefer Mozilla Observatory/SSL Labs in a browser.
