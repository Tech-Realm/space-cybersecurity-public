<!-- lp:generated:start -->
# Cybersecurity (defensive, own machines) (public packs): pack index

Space `cybersecurity-public` · category self-hosting-infra · visibility public-approved · owner waleed

## cybersecurity

### dependency-advisory-match 1.0.0

Match a project's pinned Python dependencies against an offline OSV advisory export and list the vulnerable ones

Goal: A list of our pinned packages that fall in an advisory's affected range, with the advisory id and the first fixed version, computed offline. Verified by: Fixture: 3 pinned packages, 2 advisories; exactly the one package inside an affected range is reported with its fixed version.

- path: `dependency-advisory-match/`
- keys: none
- tools: python3
- tested with: claude-opus-4
- checks: L2 test-verified · 1/1 via local-python · reliability 9/9

### file-permission-audit 1.0.0

Find world-writable files and readable private keys/secrets files under a directory we own

Goal: A list of risky permissions under a path: world-writable files/dirs (without sticky bit), private-key and .env style files readable by group/others, executable config files. Verified by: Self-test builds a temp tree with 3 planted issues (world-writable file, 0644 key file, 0644 .env) and the audit 

- path: `file-permission-audit/`
- keys: none
- tools: python3
- tested with: claude-opus-4
- checks: L2 test-verified · 1/1 via local-python · reliability 9/9

### localhost-open-ports 1.0.0

List which TCP ports are listening on this machine's loopback and flag ones not on an allow-list

Goal: A list of listening TCP ports on 127.0.0.1 (connect test, loopback only) compared with an allow-list, so unexpected local services are noticed. Verified by: Self-test opens a listener on an ephemeral loopback port and the scanner finds it and flags it as unexpected.

- path: `localhost-open-ports/`
- keys: none
- tools: python3
- tested with: claude-opus-4
- checks: L2 test-verified · 3/3 via local-python · reliability 10/10

### macos-hardening-readonly 1.0.0

Report this Mac's core security settings (FileVault, firewall, Gatekeeper, SIP, auto-updates) read-only

Goal: A one-screen read-only status of our own Mac's FileVault, application firewall, Gatekeeper, System Integrity Protection and automatic security updates, with the fix for anything off. Verified by: Parser test on captured fixture outputs gives the expected ON/OFF lines; a live run on this Mac complete

- path: `macos-hardening-readonly/`
- keys: none
- tools: python3, fdesetup, spctl, csrutil
- tested with: claude-opus-4
- checks: L2 test-verified · 2/2 via local-python · reliability 9/9

### password-policy-check 1.0.0

Check a password policy config against NIST SP 800-63B and get the gaps listed

Goal: A gap list for our password policy (min length, max length, composition rules, forced rotation, breached-list screening, lockout/throttling, MFA) versus NIST SP 800-63B. Verified by: A NIST-aligned fixture passes; a legacy policy fixture reports the 5 expected gaps.

- path: `password-policy-check/`
- keys: none
- tools: python3
- tested with: claude-opus-4
- checks: L2 test-verified · 2/2 via local-python · reliability 9/9

### sshd-config-audit 1.0.0

Audit an sshd_config for weak settings and get a pass/warn list with the fix for each

Goal: A read-only report on our own sshd_config: root login, password auth, empty passwords, X11 forwarding, MaxAuthTries, weak ciphers/MACs/KEX, each with the recommended value. Verified by: A hardened fixture scores 0 findings; a weak fixture reports the 6 expected findings.

- path: `sshd-config-audit/`
- keys: none
- tools: python3
- tested with: claude-opus-4
- checks: L2 test-verified · 2/2 via local-python · reliability 9/9

### tls-config-check 1.0.0

Check our own TLS server's protocol, cipher and certificate expiry and get a pass/fail report

Goal: A report for a TLS endpoint we run (default: a local test server): negotiated protocol (>= TLS 1.2), cipher, certificate subject/issuer, days to expiry, self-signed flag, legacy TLS 1.0/1.1 refused. Verified by: Self-test generates a 30-day self-signed cert with openssl, serves it on 127.0.0.1, and 

- path: `tls-config-check/`
- keys: none
- tools: python3, openssl
- tested with: claude-opus-4
- checks: L2 test-verified · 2/2 via local-python · reliability 9/9
<!-- lp:generated:end -->
