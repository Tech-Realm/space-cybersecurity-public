#!/usr/bin/env python3
import json, os, re, sys
def V(s): return tuple(int(x) if x.isdigit() else 0 for x in re.split(r"[.\-+]", s))
def norm(n): return re.sub(r"[-_.]+", "-", n).lower()
pins = {}
for l in open(sys.argv[1]):
    l = l.split("#")[0].strip()
    if "==" in l: n, v = l.split("=="); pins[norm(n)] = v.strip()
    elif l: print("skip (not pinned):", l)
hits = 0
for f in sorted(os.listdir(sys.argv[2])):
    if not f.endswith(".json"): continue
    adv = json.load(open(os.path.join(sys.argv[2], f)))
    for af in adv.get("affected", []):
        pk = af.get("package", {})
        if pk.get("ecosystem") != "PyPI" or norm(pk.get("name", "")) not in pins: continue
        ver = pins[norm(pk["name"])]
        for r in af.get("ranges", []):
            intro, fixed = "0", None
            for e in r.get("events", []):
                if "introduced" in e: intro = e["introduced"]
                if "fixed" in e:
                    fixed = e["fixed"]
                    if V(intro) <= V(ver) < V(fixed): print("VULNERABLE %s==%s %s fixed in %s" % (pk["name"], ver, adv["id"], fixed)); hits += 1
            if fixed is None and V(intro) <= V(ver): print("VULNERABLE %s==%s %s no fix yet" % (pk["name"], ver, adv["id"])); hits += 1
print("vulnerable=%d" % hits)
