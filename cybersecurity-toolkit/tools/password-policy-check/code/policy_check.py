#!/usr/bin/env python3
import json, sys
p = json.load(open(sys.argv[1])); gaps = []
if p.get("min_length", 0) < 8: gaps.append("min_length %s < 8 (NIST minimum; 15 if password is the only factor)" % p.get("min_length"))
if p.get("max_length", 0) < 64: gaps.append("max_length %s < 64 (allow at least 64)" % p.get("max_length"))
if p.get("composition_rules"): gaps.append("composition rules set (NIST: do not require character classes)")
if p.get("rotation_days"): gaps.append("forced rotation every %s days (NIST: only on evidence of compromise)" % p["rotation_days"])
if not p.get("breach_screening"): gaps.append("no breached/common password screening")
if not p.get("lockout_attempts") or p["lockout_attempts"] > 100: gaps.append("no rate limiting/lockout (NIST: <= 100 failed attempts)")
if not p.get("mfa"): gaps.append("MFA not offered")
print("gaps=%d" % len(gaps)); [print(" -", g) for g in gaps]
sys.exit(1 if gaps else 0)
