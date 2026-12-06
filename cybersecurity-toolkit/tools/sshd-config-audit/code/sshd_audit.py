#!/usr/bin/env python3
# Read-only sshd_config audit. Prints findings; exit 1 if any FAIL.
import sys, re
WEAK = {"ciphers": ["3des", "arcfour", "blowfish", "cbc"], "macs": ["md5", "sha1-96", "umac-64", "hmac-sha1"], "kexalgorithms": ["diffie-hellman-group1", "diffie-hellman-group14-sha1", "group-exchange-sha1"]}
cfg, block = {}, "global"
for raw in open(sys.argv[1]):
    line = raw.split("#", 1)[0].strip()
    if not line: continue
    k, _, v = line.partition(" "); k = k.lower(); v = v.strip()
    if k == "match": block = "Match " + v; continue
    cfg.setdefault((block, k), v)
def get(k, default=None):
    return cfg.get(("global", k), default)
fails = []
def need(k, ok, rec, default=None):
    v = get(k, default)
    if v is None or not ok(v.lower()): fails.append("FAIL %s=%s -> set %s" % (k, v, rec))
need("permitrootlogin", lambda v: v in ("no", "prohibit-password"), "no", "prohibit-password")
need("passwordauthentication", lambda v: v == "no", "no (keys only)", "yes")
need("permitemptypasswords", lambda v: v == "no", "no", "no")
need("x11forwarding", lambda v: v == "no", "no", "no")
need("maxauthtries", lambda v: v.isdigit() and int(v) <= 4, "3-4", "6")
need("pubkeyauthentication", lambda v: v == "yes", "yes", "yes")
for k, bad in WEAK.items():
    v = get(k)
    if v:
        hits = [a for a in v.lower().split(",") if any(b in a for b in bad)]
        if hits: fails.append("FAIL %s has weak: %s -> remove them" % (k, ",".join(hits)))
for (b, k), v in cfg.items():
    if b != "global" and k == "passwordauthentication" and v.lower() == "yes":
        fails.append("WARN %s re-enables PasswordAuthentication" % b)
print("findings=%d" % len(fails)); [print(f) for f in fails]
sys.exit(1 if any(f.startswith("FAIL") for f in fails) else 0)
