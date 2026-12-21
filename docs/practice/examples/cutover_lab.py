"""Single-writer cutover lab. Run only on dedicated Linux test VMs."""
import argparse
import fcntl
import hashlib
import os
from http.server import BaseHTTPRequestHandler, HTTPServer
from pathlib import Path

p = argparse.ArgumentParser()
p.add_argument("action", choices=["init", "source", "target", "return", "restore", "check"])
p.add_argument("kind", choices=["v2k", "n2k"])
p.add_argument("directory", type=Path)
args = p.parse_args()
os.umask(0o077)
root = args.directory.resolve(strict=True)
if not root.is_dir() or not (root / "run-id").is_file():
    p.error("Use the dedicated directory containing run-id")
run = (root / "run-id").read_text().strip()
if run != root.name or not run.endswith("-" + args.kind):
    p.error("Wrong directory or provider")
ledger = root / "orders.txt"
steps = ["base", "delta", "last", "target", "return"]


def contents(n):
    return "".join(f"{run} {i+1} {s}\n" for i, s in enumerate(steps[:n])).encode()


def count(data):
    for n in range(1, 6):
        if data == contents(n):
            return n
    raise ValueError("Unexpected ledger. Stop and compare both copies.")


def commit(data):
    temp = root / "orders.new"
    with temp.open("xb") as f:
        f.write(data)
        f.flush()
        os.fsync(f.fileno())
    os.replace(temp, ledger)
    fd = os.open(root, os.O_RDONLY | os.O_DIRECTORY)
    try:
        os.fsync(fd)
    finally:
        os.close(fd)


class Handler(BaseHTTPRequestHandler):
    def reply(self, status, data):
        self.send_response(status)
        self.send_header("Content-Type", "text/plain; charset=utf-8")
        self.send_header("X-Lab-Side", args.action)
        self.send_header("Cache-Control", "no-store")
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)

    def do_GET(self):
        self.reply(200, ledger.read_bytes()) if self.path == "/" else self.send_error(404)

    def do_POST(self):
        if self.path != "/" or self.headers.get("Content-Length") not in ("4", "5", "6"):
            return self.send_error(400)
        data = self.rfile.read(int(self.headers["Content-Length"]))
        n = count(ledger.read_bytes())
        if n not in {"source": (1, 2), "target": (3,), "return": (4,)}[args.action] or data != steps[n].encode():
            return self.reply(409, b"Out of order or duplicate\n")
        commit(contents(n + 1))
        self.reply(201, contents(n + 1))


if args.action == "check":
    data = ledger.read_bytes()
    print("rows", count(data), "sha256", hashlib.sha256(data).hexdigest())
else:
    with (root / "service.lock").open("a") as lock:
        fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
        if args.action == "init":
            with ledger.open("xb") as f:
                f.write(contents(1))
                f.flush()
                os.fsync(f.fileno())
        elif args.action == "restore":
            incoming = (root / "return.txt").read_bytes()
            if ledger.read_bytes() != contents(3) or incoming != contents(4):
                p.error("Expected the unchanged 3-row source and the verified 4-row target")
            with (root / "before-return.txt").open("xb") as f:
                f.write(contents(3))
            commit(incoming)
            print("Restored 4 rows")
        else:
            allowed = {"source": (1, 2, 3), "target": (3, 4), "return": (4, 5)}
            if count(ledger.read_bytes()) not in allowed[args.action]:
                p.error("Unexpected starting state")
            with HTTPServer(("127.0.0.1", 18111), Handler) as server:
                print("Listening", run, args.action, flush=True)
                try:
                    server.serve_forever()
                except KeyboardInterrupt:
                    pass
