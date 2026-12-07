"""GET /jobs?city=Pune&q=analyst[&fresher_only=false] -> JSON, newest first. Stdlib only: python server.py [port]"""
import json, sys
from http.server import BaseHTTPRequestHandler, HTTPServer
from urllib.parse import urlparse, parse_qs
from jobfeed.feed import load, search

JOBS = load()

class H(BaseHTTPRequestHandler):
    def do_GET(self):
        u = urlparse(self.path)
        if u.path != "/jobs":
            return self.send_error(404)
        q = parse_qs(u.query)
        one = lambda k: (q.get(k) or [None])[0]
        body = json.dumps(search(JOBS, one("city"), one("q"), one("fresher_only") != "false")).encode()
        self.send_response(200)
        self.send_header("Content-Type", "application/json")
        self.send_header("Access-Control-Allow-Origin", "*")
        self.end_headers()
        self.wfile.write(body)

if __name__ == "__main__":
    HTTPServer(("", int(sys.argv[1]) if len(sys.argv) > 1 else 8000), H).serve_forever()
