"""Install on each dedicated VM only. Serves a synthetic marker and a boot ID."""
from http.server import BaseHTTPRequestHandler, HTTPServer
from pathlib import Path
import json
import socket
import time

boot = Path("/proc/sys/kernel/random/boot_id").read_text().strip()
started = time.monotonic()
count = 0


class Service(BaseHTTPRequestHandler):
    def do_GET(self):
        global count
        if self.path != "/health":
            self.send_error(404)
            return
        count += 1
        marker = Path("/var/lib/availability/record").read_text().strip()
        data = json.dumps(dict(name=socket.gethostname(), boot=boot,
                               seq=count, record=marker,
                               uptime=round(time.monotonic()-started, 2))).encode()
        self.send_response(200)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)

    def log_message(self, *args):
        pass


if __name__ == "__main__":
    HTTPServer(("0.0.0.0", 8080), Service).serve_forever()
