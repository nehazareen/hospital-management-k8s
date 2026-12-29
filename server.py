import json
import socket
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import urlsplit

# Fictional sample records. No database or external dependencies.
PATIENTS = [
    {"id": "P001", "name": "Demo Patient 1", "department": "General Medicine", "status": "Admitted"},
    {"id": "P002", "name": "Demo Patient 2", "department": "Cardiology", "status": "Under Observation"},
    {"id": "P003", "name": "Demo Patient 3", "department": "Orthopedics", "status": "Discharged"},
]


class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        path = urlsplit(self.path).path

        if path == "/api/patients":
            self.send_json(200, {"patients": PATIENTS, "backend": socket.gethostname()})
        elif path == "/health":
            self.send_json(200, {"status": "ok"})
        else:
            self.send_json(404, {"error": "Not found"})

    def send_json(self, status, data):
        body = json.dumps(data).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(body)


if __name__ == "__main__":
    server = ThreadingHTTPServer(("0.0.0.0", 5000), Handler)
    print("Backend listening on port 5000", flush=True)
    server.serve_forever()
