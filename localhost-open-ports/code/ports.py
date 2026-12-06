#!/usr/bin/env python3
# Loopback-only TCP listener check. Refuses non-loopback hosts by design.
import socket, sys, argparse, threading
ap = argparse.ArgumentParser(); ap.add_argument("--host", default="127.0.0.1"); ap.add_argument("--range", default="1-1024")
ap.add_argument("--allow", default=""); ap.add_argument("--selftest", action="store_true"); a = ap.parse_args()
if a.host not in ("127.0.0.1", "::1", "localhost"): sys.exit("refused: loopback only")
def scan(ports):
    found = []
    for p in ports:
        s = socket.socket(); s.settimeout(0.05)
        try:
            if s.connect_ex((a.host, p)) == 0: found.append(p)
        finally: s.close()
    return found
allow = {int(x) for x in a.allow.split(",") if x}
if a.selftest:
    srv = socket.socket(); srv.bind(("127.0.0.1", 0)); srv.listen(1); port = srv.getsockname()[1]
    found = scan([port - 1, port, port + 1])
    print("selftest port found" if port in found else "selftest MISSED"); sys.exit(0 if port in found else 1)
lo, hi = map(int, a.range.split("-"))
found = scan(range(lo, hi + 1))
for p in found: print("%-6d %s" % (p, "ok" if p in allow else "UNEXPECTED"))
print("listening=%d unexpected=%d" % (len(found), len([p for p in found if p not in allow])))
