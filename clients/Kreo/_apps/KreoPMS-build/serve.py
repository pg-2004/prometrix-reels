"""Serve the downloaded KreoPMS build at http://127.0.0.1:5182/pms/ (SPA fallback to index.html)."""
import http.server, os, socketserver
ROOT = os.path.dirname(os.path.abspath(__file__))
class H(http.server.SimpleHTTPRequestHandler):
    def __init__(self, *a, **k): super().__init__(*a, directory=ROOT, **k)
    def send_head(self):
        p = self.path.split("?")[0]
        if p.startswith("/pms") and not p.startswith("/pms/assets/") and not os.path.isfile(os.path.join(ROOT, p.lstrip("/"))):
            self.path = "/pms/index.html"
        return super().send_head()
    def log_message(self, *a): pass
socketserver.TCPServer.allow_reuse_address = True
with socketserver.ThreadingTCPServer(("127.0.0.1", 5182), H) as s: s.serve_forever()
