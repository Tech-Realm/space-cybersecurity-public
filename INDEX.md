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

## self-hosting-infra

### cybersecurity-toolkit 1.0.0

6 small cybersecurity (defensive, own machines) tools in one pack, each with its own spec, fixture and check: file-permission-audit, localhost-open-ports, macos-hardening-readonly, password-policy-check, sshd-config-audit, tls-config-check.

Goal: Pick the tool for the job, read its own spec, run it from its folder.

- path: `cybersecurity-toolkit/`
- keys: none
- tools: csrutil, fdesetup, openssl, python3, spctl
- tested with: claude-fable-5-2
- checks: L1 executed · 12/12 via local · reliability 1/1
<!-- lp:generated:end -->
