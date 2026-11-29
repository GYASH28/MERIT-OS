"""Generic read-only preview host. No application source, data, or secrets committed."""
import os, re, hashlib, hmac, base64, time
from collections import deque
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

def load():
    count=int(os.environ["PREVIEW_PARTS"])
    if not 1<=count<=100: raise ValueError("Invalid preview part count")
    payload=b"".join(base64.b64decode(os.environ[f"PREVIEW_PART_{i:02d}"],validate=True) for i in range(count))
    if not 0<len(payload)<=2_000_000 or b"READ-ONLY FICTIONAL PREVIEW" not in payload:
        raise ValueError("Invalid synthetic preview")
    digest=hashlib.sha256(payload).hexdigest()
    if not hmac.compare_digest(digest,os.environ["PREVIEW_SHA256"]): raise ValueError("Preview digest mismatch")
    scripts=re.findall(rb"<script>(.*?)</script>",payload,re.S)
    if len(scripts)!=1: raise ValueError("Expected one inline script")
    script_hash=base64.b64encode(hashlib.sha256(scripts[0].replace(b"\r\n",b"\n").replace(b"\r",b"\n")).digest()).decode()
    secret=os.environ["MERITOS_PREVIEW_SECRET"]
    if not re.fullmatch(r"[A-Za-z0-9_-]{43,128}",secret): raise ValueError("Invalid review secret")
    host=os.environ["RENDER_EXTERNAL_HOSTNAME"]
    if not re.fullmatch(r"[a-z0-9-]+\.onrender\.com",host): raise ValueError("Invalid host")
    return payload,hashlib.sha256(("preview:"+secret).encode()).digest(),host,"default-src 'none'; script-src 'sha256-"+script_hash+"'; style-src 'unsafe-inline'; img-src data:; connect-src 'none'; object-src 'none'; frame-ancestors 'none'; base-uri 'none'; form-action 'none'"
PAYLOAD,AUTH,HOST,CSP=load()
FAILURES=deque(maxlen=30)
from threading import Lock
LOCK=Lock()

class Handler(BaseHTTPRequestHandler):
    server_version="ReviewGateway"
    sys_version=""
    def log_message(self,*args): pass
    def reply(self,status,body,kind="text/plain; charset=utf-8",extra=()):
        self.send_response(status)
        for k,v in [("Content-Type",kind),("Content-Length",str(len(body))),("Cache-Control","no-store, private"),("X-Content-Type-Options","nosniff"),("X-Frame-Options","DENY"),("Referrer-Policy","no-referrer"),("X-Robots-Tag","noindex, nofollow, noarchive"),("Content-Security-Policy",CSP),("Permissions-Policy","camera=(), microphone=(), geolocation=()"),("Strict-Transport-Security","max-age=86400"),*extra]:
            self.send_header(k,v)
        self.end_headers()
        if self.command!="HEAD":
            try: self.wfile.write(body)
            except (BrokenPipeError,ConnectionResetError): pass
    def do_GET(self):
        # Match only the exact path; query parameters are never used for routing or authentication.
        path=self.path.partition("?")[0]
        # Render health probes may use an internal host; only this fixed non-sensitive endpoint is exempt.
        if path=="/_health":
            return self.reply(200,b'{"status":"ok","mode":"synthetic-read-only"}',"application/json")
        if self.headers.get_all("Host")!=[HOST]: return self.reply(400,b"Invalid host")
        if path=="/robots.txt": return self.reply(200,b"User-agent: *\nDisallow: /\n")
        if path!="/": return self.reply(404,b"Not found")
        values=self.headers.get_all("Authorization") or []
        valid=False
        if len(values)==1 and len(values[0])<=512 and values[0].startswith("Basic "):
            try: valid=hmac.compare_digest(hashlib.sha256(base64.b64decode(values[0][6:],validate=True)).digest(),AUTH)
            except (ValueError,UnicodeError): pass
        if not valid:
            with LOCK:
                now=time.monotonic()
                while FAILURES and now-FAILURES[0]>=60: FAILURES.popleft()
                if len(FAILURES)>=30: return self.reply(429,b"Try again later",extra=[("Retry-After","60")])
                FAILURES.append(now)
            return self.reply(401,b"Private synthetic MeritOS review.",extra=[("WWW-Authenticate",'Basic realm="MeritOS review", charset="UTF-8"')])
        return self.reply(200,PAYLOAD,"text/html; charset=utf-8")
    do_HEAD=do_GET
    def do_POST(self): return self.reply(405,b"Read-only preview",extra=[("Allow","GET, HEAD")])
    do_PUT=do_PATCH=do_DELETE=do_OPTIONS=do_POST

if __name__=="__main__":
    ThreadingHTTPServer(("0.0.0.0",int(os.environ.get("PORT","10000"))),Handler).serve_forever()
