"""Run via stdin over the operator PC SSH session, never from the site archive."""

import ctypes
import fcntl
import hashlib
import http.client
import json
import os
import pathlib
import subprocess
import sys

p = json.loads(sys.argv[1])
root = pathlib.Path("/usr/share/nginx/html")
backup = pathlib.Path("/var/backups/ablestack-docs-deploy")
folder = backup / p["id"]
slot = folder / "site"


def require(ok, reason):
    if not ok:
        raise SystemExit(reason)


require(
    os.geteuid() == 0
    and pathlib.Path("/sys/class/dmi/id/product_uuid").read_text().strip().lower() == p["uuid"],
    "Wrong Doc VM",
)
require(
    root.resolve() == root
    and root.is_dir()
    and backup.resolve() == backup
    and folder.resolve() == folder
    and folder.parent == backup
    and slot.resolve() == slot,
    "Unexpected web or backup path",
)
require(root.stat().st_dev == backup.stat().st_dev, "Atomic exchange needs one filesystem")
libc = ctypes.CDLL(None, use_errno=True)
require(hasattr(libc, "renameat2"), "Atomic exchange unavailable")


def check_http(expected):
    for path, sha in expected.items():
        url = {"index.html": "/", "latest/index.html": "/latest/"}.get(path, "/" + path)
        conn = http.client.HTTPConnection("127.0.0.1", 80, timeout=25)
        try:
            conn.request(
                "GET", url, headers={"Host": "docs.ablecloud.io", "Accept-Encoding": "identity"}
            )
            r = conn.getresponse()
            require(
                r.status == 200 and hashlib.sha256(r.read()).hexdigest() == sha, "HTTP mismatch " + url
            )
        finally:
            conn.close()


def exchange():
    if libc.renameat2(-100, os.fsencode(root), -100, os.fsencode(slot), 2):
        raise OSError(ctypes.get_errno(), "renameat2 exchange failed")


def hashes():
    return {key: hashlib.sha256((root / key).read_bytes()).hexdigest() for key in p["checks"]}


if p["phase"] == "inspect":
    current = hashes()
    for version in json.loads((root / "versions.json").read_text()):
        require(version["version"] in p["versions"], "Missing previous version " + version["version"])
    check_http(current)
    print(json.dumps({"checks": current, "alias": os.readlink(root / "latest")}))
    sys.exit(0)

if p["phase"] == "stage":
    require(
        backup.stat().st_uid == 0 and not backup.stat().st_mode & 0o022, "Unsafe backup permissions"
    )
    folder.mkdir(mode=0o700)
    require(not folder.stat().st_mode & 0o077, "Staging folder must be private")
    slot.mkdir(mode=0o755)
    print("Created private staging folder")
    sys.exit(0)

require(p["phase"] == "activate" and slot.is_dir(), "Missing staging folder")
with (backup / ".publish.lock").open("a") as lock:
    fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
    require(hashes() == p["prior"], "Site changed during upload")
    require(os.readlink(slot / "latest") == p["version"], "Incorrect new alias")
    for name, digest in p["checks"].items():
        require(
            hashlib.sha256((slot / name).read_bytes()).hexdigest() == digest,
            "Staged file mismatch " + name,
        )
    for version in json.loads((root / "versions.json").read_text()):
        name = version["version"]
        require((slot / name / "index.html").is_file(), "Previous version missing")
    (folder / "metadata.json").write_text(json.dumps(p))
    if subprocess.run(["selinuxenabled"], check=False).returncode == 0:
        subprocess.run(
            ["chcon", "-R", "--no-dereference", "--reference=" + str(root), str(slot)], check=True
        )
    # Keep the previous site in the private slot until a separate retention review.
    exchange()
    try:
        subprocess.run(["restorecon", "-R", str(root)], check=True)
        check_http(p["checks"])
    except BaseException:
        exchange()
        check_http(p["prior"])
        print("Rolled back to previous site", file=sys.stderr)
        raise
    print("Published", p["version"], p["commit"], "backup:", slot)
