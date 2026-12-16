"""Serve the local Mike branch on loopback, including HTTP byte ranges for MP4."""
from functools import lru_cache
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
import json
import mimetypes
from pathlib import Path
import posixpath
import re
import subprocess
import sys
import threading
import time
from urllib.parse import quote, unquote, urlsplit


ROOT = Path(__file__).resolve().parents[1]
REF = "refs/heads/gh-pages"
TYPES = {".mp4": "video/mp4", ".webp": "image/webp", ".js": "application/javascript"}
_lock = threading.Lock()
_revision = None
_next_check = 0
_files = {}
_aliases = {}
_batch = None


def git(*args):
    return subprocess.check_output(["git", *args], cwd=ROOT)


def read_blob(oid):
    """Only called under _lock. The batch process reads Git object IDs, never paths."""
    global _batch
    if _batch is None or _batch.poll() is not None:
        _batch = subprocess.Popen(["git", "cat-file", "--batch"], cwd=ROOT,
                                  stdin=subprocess.PIPE, stdout=subprocess.PIPE)
    _batch.stdin.write(oid + b"\n")
    _batch.stdin.flush()
    header = _batch.stdout.readline().split()
    if len(header) != 3 or header[:2] != [oid, b"blob"]:
        raise RuntimeError("Missing Mike object")
    data = _batch.stdout.read(int(header[2]))
    if _batch.stdout.read(1) != b"\n":
        raise RuntimeError("Incomplete Mike object")
    return data


# Keep a few immutable blobs for repeated seeks into the same video.
read_video = lru_cache(maxsize=3)(read_blob)


def load_tree():
    global _revision, _next_check, _files, _aliases
    if time.monotonic() < _next_check:
        return
    revision = git("rev-parse", "--verify", REF).strip().decode("ascii")
    if revision != _revision:
        files, links = {}, {}
        for item in git("ls-tree", "-rlz", "--full-tree", revision).split(b"\0"):
            if not item:
                continue
            metadata, path = item.split(b"\t", 1)
            mode, kind, oid, size = metadata.split()
            if kind == b"blob":
                if mode == b"120000":
                    links[path.decode()] = oid
                else:
                    files[path.decode()] = (oid, int(size))
        aliases = {}
        for version in json.loads(read_blob(files["versions.json"][0])):
            for name in version.get("aliases", []):
                if name in links:
                    if read_blob(links[name]).decode() != version["version"]:
                        raise RuntimeError("Mike alias mismatch")
                    aliases[name] = version["version"]
        _files, _aliases, _revision = files, aliases, revision
    _next_check = time.monotonic() + 3


def byte_range(header, size):
    """Return a half-open interval for a single HTTP byte range, or None for 416."""
    match = re.fullmatch(r"bytes=(\d{0,20})-(\d{0,20})", header.strip())
    if not match or not any(match.groups()) or size <= 0:
        return None
    left, right = match.groups()
    start = int(left) if left else max(0, size - int(right))
    stop = min(size, int(right) + 1) if left and right else size
    return (start, stop) if start < stop else None


class Preview(BaseHTTPRequestHandler):
    timeout = 15

    def do_GET(self):
        try:
            self.serve_page()
        except ConnectionError:
            # Browsers disconnect when the user selects another playback position.
            pass

    do_HEAD = do_GET

    def serve_page(self):
        url = urlsplit(self.path)
        path = posixpath.normpath("/" + unquote(url.path)).lstrip("/")
        first, sep, tail = path.partition("/")
        with _lock:
            load_tree()
            key = _aliases.get(first, first) + sep + tail
            entry = _files.get(key)
            redirect = False
            if not entry:
                key = posixpath.join(key, "index.html")
                entry = _files.get(key)
                redirect = not url.path.endswith("/")
        if not entry:
            return self.send_error(404)
        if redirect:
            self.send_response(301)
            self.send_header("Location", "/" + quote(path) + "/" + ("?" + url.query if url.query else ""))
            self.end_headers()
            return

        oid, size = entry
        etag = f'"{oid.decode()}"'
        ext = posixpath.splitext(key)[1].lower()
        request = self.headers.get("Range") if ext == ".mp4" else None
        if self.headers.get("If-Range", etag) != etag:
            request = None
        interval = byte_range(request, size) if request else (0, size)
        if interval is None:
            self.send_response(416)
            self.send_header("Content-Range", f"bytes */{size}")
            self.send_header("Content-Length", "0")
            self.end_headers()
            return
        start, stop = interval
        self.send_response(206 if request else 200)
        if ext == ".mp4":
            self.send_header("Accept-Ranges", "bytes")
        if request:
            self.send_header("Content-Range", f"bytes {start}-{stop - 1}/{size}")
        self.send_header("Content-Type", TYPES.get(ext) or mimetypes.guess_type(key)[0] or "application/octet-stream")
        self.send_header("Content-Length", str(stop - start))
        self.send_header("ETag", etag)
        self.send_header("Cache-Control", "no-cache")
        self.end_headers()
        if self.command == "GET":
            with _lock:
                data = read_video(oid) if ext == ".mp4" else read_blob(oid)
            self.wfile.write(memoryview(data)[start:stop])


def main():
    port = int(sys.argv[1]) if len(sys.argv) > 1 else 8001
    load_tree()
    with ThreadingHTTPServer(("127.0.0.1", port), Preview) as server:
        print(f"http://127.0.0.1:{server.server_port}/", flush=True)
        server.serve_forever()


if __name__ == "__main__":
    main()
