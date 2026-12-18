"""Local HTTP server, 127.0.0.1 only, stdlib only."""
import json
from http.server import BaseHTTPRequestHandler, HTTPServer
from .core import PORT, demo_garments, plan
from .web import PAGE

class Handler(BaseHTTPRequestHandler):
    def log_message(self, *args):
        pass
    def _json(self, code, obj):
        body = json.dumps(obj).encode()
        self.send_response(code)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers(); self.wfile.write(body)
    def do_GET(self):
        if self.path == "/api/health":
            self._json(200, {"ok": True, "agente": "ara2094", "porta": PORT})
        elif self.path == "/api/demo":
            self._json(200, plan(demo_garments()))
        elif self.path in ("/", "/index.html"):
            body = PAGE.encode()
            self.send_response(200)
            self.send_header("Content-Type", "text/html; charset=utf-8")
            self.send_header("Content-Length", str(len(body)))
            self.end_headers(); self.wfile.write(body)
        else:
            self._json(404, {"error": "not found"})
    def do_POST(self):
        if self.path != "/api/plan":
            self._json(404, {"error": "not found"}); return
        try:
            length = min(int(self.headers.get("Content-Length", 0)), 1_000_000)
            body = json.loads(self.rfile.read(length) or b"{}")
            self._json(200, plan(body.get("garments")))
        except Exception as e:
            self._json(400, {"error": str(e)})

def serve(port=PORT):
    HTTPServer(("127.0.0.1", port), Handler).serve_forever()
