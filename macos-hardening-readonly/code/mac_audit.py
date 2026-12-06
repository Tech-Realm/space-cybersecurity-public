#!/usr/bin/env python3
# Read-only. Only status/read commands are run.
import subprocess, sys, json
CMDS = {"filevault": ["fdesetup", "status"], "firewall": ["/usr/libexec/ApplicationFirewall/socketfilterfw", "--getglobalstate"],
        "gatekeeper": ["spctl", "--status"], "sip": ["csrutil", "status"],
        "auto_security_updates": ["defaults", "read", "/Library/Preferences/com.apple.SoftwareUpdate", "CriticalUpdateInstall"]}
FIX = {"filevault": "System Settings > Privacy & Security > FileVault", "firewall": "System Settings > Network > Firewall",
       "gatekeeper": "System Settings > Privacy & Security > Allow apps from App Store and identified developers",
       "sip": "Recovery mode: csrutil enable", "auto_security_updates": "System Settings > General > Software Update > Automatic updates"}
def parse(k, out):
    o = out.lower()
    if k == "filevault": return "on" in o and "off" not in o
    if k == "firewall": return "enabled" in o or "state = 1" in o or "state = 2" in o
    if k == "gatekeeper": return "assessments enabled" in o
    if k == "sip": return "enabled" in o and "disabled" not in o
    if k == "auto_security_updates": return o.strip() in ("1", "")
def run(k):
    try: p = subprocess.run(CMDS[k], capture_output=True, text=True, timeout=10); return p.stdout + p.stderr
    except Exception as e: return "unavailable: %s" % e
outs = json.load(open(sys.argv[2])) if sys.argv[1:2] == ["--fixture"] else {k: run(k) for k in CMDS}
off = 0
for k in CMDS:
    o = outs.get(k, ""); ok = parse(k, o) if "unavailable" not in o else None
    if ok is False: off += 1
    print("%-22s %s%s" % (k, {True: "ON", False: "OFF", None: "UNKNOWN"}[ok], "" if ok else "  -> " + FIX[k]))
print("off=%d" % off)
