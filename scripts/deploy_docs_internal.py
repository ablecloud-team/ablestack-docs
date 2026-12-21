#!/usr/bin/env python3
"""Install an upstream static-site artifact from an internal operator PC."""

from __future__ import annotations

import argparse
import base64
import getpass
import hashlib
import json
import os
import posixpath
import re
import shlex
import shutil
import subprocess
import tarfile
import tempfile
import zipfile
from pathlib import Path, PurePosixPath

REPOSITORY = "ablecloud-team/ablestack-docs"
WEB_ROOT = "/usr/share/nginx/html"
# SHA-256 of the approved management address, Ed25519 public key and DMI UUID,
# one per line. Changing a GitHub variable alone cannot redirect a root login.
TARGET_PIN = "e98f73c3693ce3d54a6db5172b6bd5fa6b4d85857d5813f02004a59e7615ba6f"


def require(condition, message):
    if not condition:
        raise ValueError(message)


def sha256(path):
    with Path(path).open("rb") as source:
        return hashlib.file_digest(source, "sha256").hexdigest()


def validate_target(host, host_key, vm_uuid):
    require(
        re.fullmatch(r"[0-9.]+", host) and re.fullmatch(r"[0-9a-f-]{36}", vm_uuid),
        "Invalid host or UUID",
    )
    parts = host_key.split()
    require(
        len(parts) == 2
        and parts[0] == "ssh-ed25519"
        and base64.b64decode(parts[1], validate=True).startswith(b"\0\0\0\x0bssh-ed25519\0\0\0\x20"),
        "Invalid Ed25519 host key",
    )
    identity = f"{host}\n{host_key}\n{vm_uuid}\n".encode()
    require(hashlib.sha256(identity).hexdigest() == TARGET_PIN, "Unapproved Docs VM identity")


def safe_extract(archive, destination):
    """Accept Mike's relative aliases, rejecting links and files outside the site."""
    with tarfile.open(archive, "r:gz") as source:
        members = source.getmembers()
        for member in members:
            path = PurePosixPath(member.name)
            require(
                not path.is_absolute() and ".." not in path.parts and ".git" not in path.parts,
                "Unsafe archive path",
            )
            require(
                member.isfile() or member.isdir() or member.issym() or member.islnk(),
                "Special archive entry forbidden",
            )
            if member.issym() or member.islnk():
                target = member.linkname
                require(not PurePosixPath(target).is_absolute(), "Absolute archive link forbidden")
                resolved = posixpath.normpath(
                    posixpath.join(str(path.parent) if member.issym() else ".", target)
                )
                require(
                    resolved != ".." and not resolved.startswith("../"),
                    "Archive link escapes site root",
                )
            member.mode &= 0o777
        source.extractall(destination, members=members, filter="data")
    root = Path(destination).resolve()
    for path in root.rglob("*"):
        require(path.resolve().is_relative_to(root), "Extracted alias escapes site root")
    for name in ("index.html", "versions.json", "latest/index.html"):
        require((root / name).is_file(), "Incomplete versioned site: " + name)


def github(path):
    return json.loads(
        subprocess.check_output(["gh", "api", "--hostname", "github.com", f"repos/{REPOSITORY}/{path}"])
    )


def check_run(run, jobs):
    require(
        run["head_branch"] == "master"
        and run["head_repository"]["full_name"] == REPOSITORY
        and run["event"] in ("push", "workflow_dispatch")
        and run["path"] == ".github/workflows/deploy-docs.yml",
        "Not a trusted master build",
    )
    require(
        any(j["name"] == "build" and j["conclusion"] == "success" for j in jobs),
        "No successful build job in this attempt",
    )
    require(re.fullmatch("[0-9a-f]{40}", run["head_sha"]), "Expected a full commit SHA")


def metadata(run_id):
    run = github(f"actions/runs/{run_id}")
    attempt = int(run["run_attempt"])
    jobs = github(f"actions/runs/{run_id}/attempts/{attempt}/jobs")["jobs"]
    check_run(run, jobs)
    artifacts = github(f"actions/runs/{run_id}/artifacts")["artifacts"]
    matches = [a for a in artifacts if a["name"] == "docs-deploy-payload" and not a["expired"]]
    require(len(matches) == 1, "Expected one unexpired deployment artifact")
    artifact = matches[0]
    require(
        artifact["workflow_run"]["head_sha"] == run["head_sha"]
        and artifact["workflow_run"]["id"] == run_id,
        "Artifact provenance mismatch",
    )
    require(
        re.fullmatch("sha256:[0-9a-f]{64}", artifact.get("digest") or ""), "Missing artifact digest"
    )
    return run["head_sha"], attempt, artifact


def unpack(artifact, archive, work):
    if not archive:
        archive = work / "payload.zip"
        with archive.open("xb") as output:
            subprocess.run(
                [
                    "gh",
                    "api",
                    "--hostname",
                    "github.com",
                    f"repos/{REPOSITORY}/actions/artifacts/{int(artifact['id'])}/zip",
                ],
                stdout=output,
                check=True,
                timeout=3600,
            )
    require("sha256:" + sha256(archive) == artifact["digest"], "GitHub artifact digest mismatch")
    # Never import or run a helper packaged with a previous workflow.
    payload = work / "site.tar.gz"
    with zipfile.ZipFile(archive) as z:
        require(z.namelist().count("docs-site.tar.gz") == 1, "Invalid payload")
        with z.open("docs-site.tar.gz") as src, payload.open("xb") as dst:
            shutil.copyfileobj(src, dst, length=4 * 1024 * 1024)
    site = work / "site"
    site.mkdir()
    safe_extract(payload, site)
    return site


def site_manifest(site, commit):
    versions = json.loads((site / "versions.json").read_text(encoding="utf8"))
    latest = [row["version"] for row in versions if "latest" in row.get("aliases", [])]
    require(
        len(latest) == 1
        and (site / "latest").is_symlink()
        and os.readlink(site / "latest") == latest[0],
        "Invalid latest alias",
    )
    require(latest[0] not in (".", "..", "latest") and "/" not in latest[0], "Invalid version")
    require(
        commit[:7] in (site / "latest/index.html").read_text(encoding="utf8"), "Wrong build in latest"
    )
    with (site / "latest/index.pdf").open("rb") as pdf:
        require(pdf.read(5) == b"%PDF-", "Missing home PDF")
    names = [row["version"] for row in versions]
    for name in names:
        require(
            name not in ("", ".", "..", "latest")
            and "/" not in name
            and (site / name / "index.html").is_file(),
            "Missing version index",
        )
    return {
        "versions": names,
        "version": latest[0],
        "commit": commit,
        "checks": {
            name: sha256(site / name)
            for name in (
                "index.html",
                "versions.json",
                "latest/index.html",
                "latest/index.pdf",
                "latest/search/search_index.json",
            )
        },
    }


def ssh_command(host_file):
    return [
        "ssh",
        "-F",
        "/dev/null",
        "-p",
        "22",
        "-o",
        "StrictHostKeyChecking=yes",
        "-o",
        "UserKnownHostsFile=" + str(host_file),
        "-o",
        "GlobalKnownHostsFile=/dev/null",
        "-o",
        "HostKeyAlgorithms=ssh-ed25519",
        "-o",
        "IdentityAgent=none",
        "-o",
        "PubkeyAuthentication=no",
        "-o",
        "PreferredAuthentications=password",
        "-o",
        "KbdInteractiveAuthentication=no",
        "-o",
        "NumberOfPasswordPrompts=1",
        "-o",
        "ClearAllForwardings=yes",
        "-o",
        "ProxyCommand=none",
        "-o",
        "ProxyJump=none",
        "-o",
        "ConnectTimeout=12",
        "-o",
        "ServerAliveInterval=20",
        "-o",
        "ServerAliveCountMax=4",
    ]


# The VM reads this program from stdin. It never fetches code or content.
REMOTE = Path(__file__).with_name("docs_vm_publish.py").read_text(encoding="utf8")


def publish(site, manifest, run_id, attempt, host, host_key, vm_uuid, password, apply=False):
    validate_target(host, host_key, vm_uuid)
    require(len(password) >= 16 and "\n" not in password, "Invalid SSH password")
    require(
        type(run_id) is int and run_id > 0 and type(attempt) is int and attempt > 0,
        "Invalid run identifier",
    )
    with tempfile.TemporaryDirectory(prefix="docs-pin-") as tmp:
        known = Path(tmp) / "known_hosts"
        known.write_text(host + " " + host_key + "\n")
        ssh = ssh_command(known)
        vm = "root@" + host
        meta = dict(manifest, uuid=vm_uuid, id=f"{run_id}-{attempt}-{os.urandom(5).hex()}")

        def run(args, data=None, timeout=300):
            result = subprocess.run(
                ["sshpass", "-e", *args],
                check=False,
                text=True,
                input=data,
                capture_output=True,
                env=dict(os.environ, SSHPASS=password),
                timeout=timeout,
            )
            if result.returncode:
                raise RuntimeError(
                    result.stderr.replace(password, "[REDACTED]")[-600:]
                    or f"SSH/rsync exited {result.returncode}"
                )
            return result.stdout.strip()

        def remote(phase):
            command = "python3 -I - " + shlex.quote(json.dumps(dict(meta, phase=phase)))
            return run([*ssh, vm, command], REMOTE)

        before = json.loads(remote("inspect"))
        meta["prior"] = before["checks"]
        print("Verified host key, VM UUID and loopback HTTP:", before["alias"], flush=True)
        args = [
            "rsync",
            "-a",
            "--checksum",
            "--no-devices",
            "--no-specials",
            "--safe-links",
            "--chown=root:root",
            "--chmod=Du=rwx,Dgo=rx,Fu=rw,Fgo=r",
            "-e",
            shlex.join(ssh),
        ]
        if before["checks"] == manifest["checks"] and not run(
            [
                *args,
                "--dry-run",
                "--delete",
                "--itemize-changes",
                str(site) + "/",
                vm + ":" + WEB_ROOT + "/",
            ],
            timeout=1800,
        ):
            print("Already deployed and verified")
            return
        if not apply:
            print(
                run(
                    [
                        *args,
                        "--stats",
                        "--dry-run",
                        "--delete",
                        str(site) + "/",
                        vm + ":" + WEB_ROOT + "/",
                    ],
                    timeout=1800,
                )
            )
            print("Dry run passed. No production files changed.")
            return
        print(remote("stage"), flush=True)
        target = vm + ":/var/backups/ablestack-docs-deploy/" + meta["id"] + "/site/"
        print(
            run([*args, "--stats", "--copy-dest=" + WEB_ROOT, str(site) + "/", target], timeout=3600),
            flush=True,
        )
        diff = run(
            [*args, "--dry-run", "--delete", "--itemize-changes", str(site) + "/", target], timeout=1800
        )
        require(not diff.strip(), "Staging verification found differences")
        require(
            github("commits/master")["sha"] == manifest["commit"], "Upstream advanced during upload"
        )
        print(remote("activate"))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("run_id", type=int, help="GitHub Actions master build run ID")
    parser.add_argument("--artifact", type=Path, help="Previously downloaded, unmodified artifact ZIP")
    parser.add_argument("--apply", action="store_true", help="Switch production after validation")
    args = parser.parse_args()
    require(not os.environ.get("GITHUB_ACTIONS"), "Run only from the internal management PC")
    require(args.run_id > 0, "Invalid run ID")
    commit, attempt, artifact = metadata(args.run_id)
    require(github("commits/master")["sha"] == commit, "Build is not current upstream master")
    values = {
        v["name"]: v["value"] for v in github("environments/docs-production/variables")["variables"]
    }
    host, key, uuid = (values["DOCS_DEPLOY_" + n] for n in ("HOST", "HOST_KEY", "VM_UUID"))
    validate_target(host, key, uuid.lower())
    print("Verified upstream build:", commit, flush=True)
    with tempfile.TemporaryDirectory(prefix="docs-release-") as temp:
        site = unpack(artifact, args.artifact, Path(temp))
        manifest = site_manifest(site, commit)
        print("Verified deployment artifact:", artifact["digest"], manifest["version"], flush=True)
        password = getpass.getpass("Doc VM SSH password: ")
        publish(site, manifest, args.run_id, attempt, host, key, uuid.lower(), password, args.apply)


if __name__ == "__main__":
    main()
