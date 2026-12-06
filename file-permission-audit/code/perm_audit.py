#!/usr/bin/env python3
import os, stat, sys, tempfile, re
SECRET = re.compile(r"(^id_(rsa|ed25519|ecdsa|dsa)$|\.pem$|\.key$|^\.env(\..+)?$|credentials|\.p12$)")
def audit(root):
    out = []
    for d, dirs, files in os.walk(root):
        dirs[:] = [x for x in dirs if x not in (".git", "node_modules")]
        for n in dirs + files:
            p = os.path.join(d, n); st = os.lstat(p)
            if stat.S_ISLNK(st.st_mode): continue
            m = st.st_mode
            if m & stat.S_IWOTH and not (stat.S_ISDIR(m) and m & stat.S_ISVTX): out.append(("WORLD-WRITABLE", p, m))
            if stat.S_ISREG(m) and SECRET.search(n) and m & (stat.S_IRGRP | stat.S_IROTH): out.append(("SECRET-READABLE", p, m))
    return out
if sys.argv[1:] == ["--selftest"]:
    t = tempfile.mkdtemp()
    def mk(n, mode):
        p = os.path.join(t, n); open(p, "w").write("synthetic placeholder\n"); os.chmod(p, mode)
    mk("notes.txt", 0o644); mk("open.sh", 0o777); mk("id_ed25519", 0o644); mk(".env", 0o644); mk("ok.key", 0o600)
    root = t
else: root = sys.argv[1]
res = audit(root)
for kind, p, m in res: print("%-16s %s %s" % (kind, oct(m & 0o7777), os.path.relpath(p, root)))
print("issues=%d" % len(res))
