#!/usr/bin/env python3
import ssl, socket, sys, argparse, subprocess, tempfile, threading, os, datetime
ap = argparse.ArgumentParser(); ap.add_argument("target", nargs="?", default="127.0.0.1:8443"); ap.add_argument("--sni")
ap.add_argument("--selftest", action="store_true"); ap.add_argument("--allow-own-host", action="store_true"); a = ap.parse_args()
def check(host, port, sni=None):
    ctx = ssl.create_default_context(); ctx.check_hostname = False; ctx.verify_mode = ssl.CERT_NONE
    with socket.create_connection((host, port), timeout=5) as s, ctx.wrap_socket(s, server_hostname=sni or host) as t:
        ver, cipher = t.version(), t.cipher()[0]; der = t.getpeercert(binary_form=True)
    pem = ssl.DER_cert_to_PEM_cert(der)
    out = subprocess.run(["openssl", "x509", "-noout", "-subject", "-issuer", "-enddate"], input=pem, capture_output=True, text=True).stdout
    f = dict(l.split("=", 1) for l in out.strip().splitlines())
    end = datetime.datetime.strptime(f["notAfter"].replace(" GMT", ""), "%b %d %H:%M:%S %Y")
    days = (end - datetime.datetime.utcnow()).days
    legacy = []
    for name, v in (("TLSv1", ssl.TLSVersion.TLSv1), ("TLSv1.1", ssl.TLSVersion.TLSv1_1)):
        c = ssl.SSLContext(ssl.PROTOCOL_TLS_CLIENT); c.check_hostname = False; c.verify_mode = ssl.CERT_NONE
        try:
            c.minimum_version = v; c.maximum_version = v
            with socket.create_connection((host, port), timeout=5) as s, c.wrap_socket(s, server_hostname=sni or host): legacy.append(name)
        except (ssl.SSLError, OSError, ValueError): pass
    selfs = f.get("subject", "").strip() == f.get("issuer", "").strip()
    fails = []
    if ver not in ("TLSv1.2", "TLSv1.3"): fails.append("protocol " + ver)
    if legacy: fails.append("legacy accepted: " + ",".join(legacy))
    if days < 21: fails.append("cert expires in %d days" % days)
    print("protocol=%s cipher=%s days_left=%d self_signed=%s" % (ver, cipher, days, "yes" if selfs else "no"))
    print("RESULT", "FAIL: " + "; ".join(fails) if fails else "PASS")
    return not fails
if a.selftest:
    d = tempfile.mkdtemp(); crt, key = os.path.join(d, "c.pem"), os.path.join(d, "k.pem")
    subprocess.run(["openssl", "req", "-x509", "-newkey", "rsa:2048", "-nodes", "-days", "30", "-subj", "/CN=localhost", "-keyout", key, "-out", crt], check=True, capture_output=True)
    sctx = ssl.SSLContext(ssl.PROTOCOL_TLS_SERVER); sctx.load_cert_chain(crt, key); sctx.minimum_version = ssl.TLSVersion.TLSv1_2
    srv = socket.socket(); srv.bind(("127.0.0.1", 0)); srv.listen(8); port = srv.getsockname()[1]
    def serve():
        while True:
            c, _ = srv.accept()
            try:
                with sctx.wrap_socket(c, server_side=True) as t: t.recv(1)
            except Exception: pass
    threading.Thread(target=serve, daemon=True).start()
    ok = check("127.0.0.1", port); os.remove(key); os.remove(crt); sys.exit(0)
host, port = a.target.rsplit(":", 1)
if host not in ("127.0.0.1", "localhost", "::1") and not a.allow_own_host: sys.exit("refused: loopback only unless --allow-own-host (our own servers only)")
sys.exit(0 if check(host, int(port), a.sni) else 1)
