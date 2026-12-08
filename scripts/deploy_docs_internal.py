#!/usr/bin/env python3
"""Deploy only a digest-verified build over password-only, pinned management SSH."""
from __future__ import annotations

import base64
import hashlib
import ipaddress
import json
import os
from pathlib import Path, PurePosixPath
import posixpath
import re
import shlex
import subprocess
import sys
import tarfile
import tempfile
import time
import urllib.request

REPOSITORY = "ablecloud-team/ablestack-docs"
WEB_ROOT = "/usr/share/nginx/html"
PUBLIC_URL = "https://docs.ablecloud.io"
ARCHIVES = ("1.0 Allo", "2.0 Bronto", "3.0 Cerato")
MANAGEMENT = tuple(ipaddress.ip_network(n) for n in ("10.10.0.0/16", "172.16.0.0/24"))


def require(condition, message):
    if not condition:
        raise ValueError(message)


def sha256(path):
    digest = hashlib.sha256()
    with Path(path).open("rb") as source:
        for block in iter(lambda: source.read(8 * 1024 * 1024), b""):
            digest.update(block)
    return digest.hexdigest()


def validate_target(host, host_key, vm_uuid):
    address = ipaddress.ip_address(host)
    require(address.version == 4 and any(address in n for n in MANAGEMENT), "Management IPv4 address required")
    require(str(address) != "172.16.0.9", "The public SSH relay is not a deployment target")
    require(re.fullmatch(r"[0-9a-f-]{36}", vm_uuid) is not None, "Verified VM UUID required")
    parts = host_key.split()
    require(len(parts) == 2 and parts[0] == "ssh-ed25519", "Independently verified ed25519 host key required")
    require(len(base64.b64decode(parts[1], validate=True)) == 51, "Invalid ed25519 public host key")


def safe_extract(archive, destination):
    """Reject escapes/devices before extracting the trusted build, including aliases."""
    with tarfile.open(archive, "r:gz") as source:
        members = source.getmembers()
        for member in members:
            path = PurePosixPath(member.name)
            require(not path.is_absolute() and ".." not in path.parts and ".git" not in path.parts, "Unsafe archive path")
            require(member.isfile() or member.isdir() or member.issym() or member.islnk(), "Special archive entry forbidden")
            if member.issym() or member.islnk():
                target = member.linkname
                require(not PurePosixPath(target).is_absolute(), "Absolute archive link forbidden")
                resolved = posixpath.normpath(posixpath.join(str(path.parent) if member.issym() else ".", target))
                require(resolved != ".." and not resolved.startswith("../"), "Archive link escapes site root")
            member.mode &= 0o777
        if hasattr(tarfile, "data_filter"):
            source.extractall(destination, members=members, filter="data")
        else:
            source.extractall(destination, members=members)
    root = Path(destination).resolve()
    for path in root.rglob("*"):
        require(path.resolve().is_relative_to(root), "Extracted alias escapes site root")
    for name in ("index.html", "release.json", "versions.json", "latest/index.html", "latest/index.pdf",
                 "4.0 Diplo/index.html", "4.0 Diplo/index.pdf", "pagefind/pagefind.js", "sitemap.xml"):
        require((root / name).is_file(), "Incomplete Docusaurus site: " + name)
    versions = json.loads((root / "versions.json").read_text(encoding="utf-8"))
    require({version["version"] for version in versions} == {"4.0 Diplo", *ARCHIVES}, "Version manifest is incomplete")


def run(args, *, password, **kwargs):
    process = subprocess.run(args, text=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE, **kwargs)
    if process.returncode:
        detail = process.stderr.replace(password, "[REDACTED]")[-1500:]
        raise RuntimeError("Deployment command failed: " + detail)
    return process.stdout


def verify_http(commit, run_id):
    paths = ["/", "/release.json", "/latest/", "/4.0%20Diplo/", "/latest/index.pdf", "/pagefind/pagefind.js"]
    paths.extend("/" + name.replace(" ", "%20") + "/" for name in ARCHIVES)
    for path in paths:
        for attempt in range(8):
            try:
                request = urllib.request.Request(
                    PUBLIC_URL + path + "?deployment=" + run_id,
                    method="GET" if path in ("/release.json", "/latest/index.pdf") else "HEAD",
                    headers={"Range": "bytes=0-4"} if path.endswith(".pdf") else {},
                )
                with urllib.request.urlopen(request, timeout=20) as response:
                    if path == "/latest/index.pdf":
                        require(response.read(5) == b"%PDF-", "Public response is not a PDF")
                    else:
                        require(response.status == 200, "Public site did not return HTTP 200")
                    if path == "/release.json":
                        require(json.load(response)["commit"] == commit, "Public site is not the build just deployed")
                break
            except Exception:
                if attempt == 7:
                    raise
                time.sleep(3)


def main():
    require(os.environ.get("GITHUB_REPOSITORY") == REPOSITORY and os.environ.get("GITHUB_REF") == "refs/heads/master", "Only the upstream master deployment may run internally")
    commit = os.environ["GITHUB_SHA"]
    require(re.fullmatch(r"[0-9a-f]{40}", commit) is not None, "Build commit required")
    host = os.environ["DOCS_DEPLOY_HOST"]
    host_key = os.environ["DOCS_DEPLOY_HOST_KEY"]
    vm_uuid = os.environ["DOCS_DEPLOY_VM_UUID"].lower()
    validate_target(host, host_key, vm_uuid)
    password = os.environ.get("SSHPASS", "")
    require(len(password) >= 16 and "\n" not in password, "A strong deployment password Secret is required")
    archive = Path(sys.argv[1]).resolve()
    expected = os.environ["EXPECTED_SITE_SHA256"]
    require(re.fullmatch(r"[0-9a-f]{64}", expected) is not None and sha256(archive) == expected, "Build payload digest mismatch")
    run_id = os.environ["GITHUB_RUN_ID"]
    attempt = os.environ.get("GITHUB_RUN_ATTEMPT", "1")
    require(run_id.isdigit() and attempt.isdigit(), "Invalid deployment run identifier")
    dry_run_setting = os.environ["DOCS_DEPLOY_DRY_RUN"]
    require(dry_run_setting in ("true", "false"), "Explicit dry-run setting required")
    dry_run = dry_run_setting == "true"
    with tempfile.TemporaryDirectory(prefix="docs-deploy-", dir=os.environ["RUNNER_TEMP"]) as temporary:
        temporary = Path(temporary)
        site = temporary / "site"
        site.mkdir()
        safe_extract(archive, site)
        require(json.loads((site / "release.json").read_text(encoding="utf-8"))["commit"] == commit,
                "Payload build commit mismatch")
        known_hosts = temporary / "known_hosts"
        known_hosts.write_text(host + " " + host_key + "\n", encoding="utf-8")
        known_hosts.chmod(0o600)
        ssh = ["ssh", "-p", "22", "-o", "StrictHostKeyChecking=yes", "-o", "UserKnownHostsFile=" + str(known_hosts), "-o", "GlobalKnownHostsFile=/dev/null", "-o", "HostKeyAlgorithms=ssh-ed25519", "-o", "PubkeyAuthentication=no", "-o", "IdentityAgent=none", "-o", "PreferredAuthentications=password", "-o", "KbdInteractiveAuthentication=no", "-o", "NumberOfPasswordPrompts=1", "-o", "ConnectTimeout=15"]
        remote = "root@" + host
        backup = "/var/backups/ablestack-docs-deploy/" + run_id + "-" + attempt
        metadata = json.dumps({"uuid": vm_uuid, "root": WEB_ROOT, "backup": backup, "commit": commit, "archives": ARCHIVES})
        identity = "import pathlib,sys,json; p=json.loads(sys.argv[1]); assert pathlib.Path('/sys/class/dmi/id/product_uuid').read_text().strip().lower()==p['uuid']; assert pathlib.Path(p['root']).resolve()==pathlib.Path('/usr/share/nginx/html')"
        preflight = identity + "; r=pathlib.Path(p['root']); assert all((r/v/'index.html').is_file() for v in p['archives']), 'Archived version is missing'"
        run(["sshpass", "-e", *ssh, remote, "python3 -c " + shlex.quote(preflight) + " " + shlex.quote(metadata)], password=password, timeout=40)
        if not dry_run:
            preserve = identity + "; import subprocess; b=pathlib.Path(p['backup']); b.mkdir(mode=0o700,parents=True,exist_ok=True); assert not (b/'site').exists(); subprocess.run(['cp','-a','--reflink=auto',p['root'],str(b/'site')],check=True); (b/'metadata.json').write_text(json.dumps(p))"
            run(["sshpass", "-e", *ssh, remote, "python3 -c " + shlex.quote(preserve) + " " + shlex.quote(metadata)], password=password, timeout=180)
        try:
            args = ["sshpass", "-e", "rsync", "-aHz", "--delay-updates", "--delete-delay", "--exclude=.git",
                    "--chown=root:root", "--chmod=Du=rwx,Dgo=rx,Fu=rw,Fgo=r", "-e", shlex.join(ssh)]
            args.extend("--exclude=/" + archive + "/" for archive in ARCHIVES)
            if dry_run:
                args.append("--dry-run")
            run([*args, str(site) + "/", remote + ":" + WEB_ROOT + "/"], password=password, timeout=1200)
            if not dry_run:
                verify = preflight + "; import subprocess; subprocess.run(['restorecon','-R',p['root']],check=True); assert json.loads((r/'release.json').read_text())['commit']==p['commit']; assert (r/'latest/index.pdf').is_file()"
                run(["sshpass", "-e", *ssh, remote, "python3 -c " + shlex.quote(verify) + " " + shlex.quote(metadata)], password=password, timeout=120)
                verify_http(commit, run_id + "-" + attempt)
        except Exception:
            if not dry_run:
                restore = identity + "; import subprocess; b=pathlib.Path(p['backup'])/'site'; assert b.is_dir() and b.parent.parent==pathlib.Path('/var/backups/ablestack-docs-deploy'); subprocess.run(['rsync','-aH','--delete',str(b)+'/',p['root']+'/'],check=True); subprocess.run(['restorecon','-R',p['root']],check=True)"
                run(["sshpass", "-e", *ssh, remote, "python3 -c " + shlex.quote(restore) + " " + shlex.quote(metadata)], password=password, timeout=180)
            raise
    print("Pinned internal SSH deployment, exact build and public HTTP/PDF verification passed" if not dry_run else "Internal SSH dry-run passed; no production files changed")


if __name__ == "__main__":
    main()
