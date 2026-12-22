import os
from http.server import BaseHTTPRequestHandler, HTTPServer
from pathlib import Path
import json

from analyzer import analyze_code

HTML_FILE = Path(__file__).with_name("index.html")


class MOYOHandler(BaseHTTPRequestHandler):

    def send_json(self, data, status=200):
        response = json.dumps(data).encode("utf-8")

        self.send_response(status)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(response)))
        self.end_headers()
        self.wfile.write(response)

    def do_GET(self):
        if self.path == "/":
            if not HTML_FILE.exists():
                self.send_json({"error": "HTML file not found"}, 404)
                return

            content = HTML_FILE.read_bytes()

            self.send_response(200)
            self.send_header("Content-Type", "text/html; charset=utf-8")
            self.send_header("Content-Length", str(len(content)))
            self.end_headers()
            self.wfile.write(content)

        elif self.path == "/health":
            self.send_json({
                "project": "MO-YO",
                "status": "online",
                "version": "0.1.0"
            })

        else:
            self.send_json({"error": "Endpoint not found"}, 404)

    def do_POST(self):
        if self.path != "/analyze":
            self.send_json({"error": "Endpoint not found"}, 404)
            return

        try:
            length = int(self.headers.get("Content-Length", 0))

            if length <= 0 or length > 1_000_000:
                self.send_json({"error": "Invalid request size"}, 400)
                return

            body = self.rfile.read(length)
            request = json.loads(body)

            if not isinstance(request, dict):
                raise ValueError()

            code = request.get("code")

            if not isinstance(code, str):
                raise ValueError()

            self.send_json(analyze_code(code))

        except (ValueError, json.JSONDecodeError):
            self.send_json({
                "error": "Invalid JSON or code input"
            }, 400)


if __name__ == "__main__":
    port = int(os.environ.get("PORT", 8000))
    server = HTTPServer(("0.0.0.0", port), MOYOHandler)

    print(f"MO-YO API is running on port {port}")

    server.serve_forever()
