import base64
import hashlib
import importlib.util
import io
import json
import runpy
import struct
import sys
import tarfile
import tempfile
import unittest
from pathlib import Path
from unittest import mock

import yaml

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location(
    "internal_deploy", ROOT / "scripts/deploy_docs_internal.py"
)
deploy = importlib.util.module_from_spec(spec)
spec.loader.exec_module(deploy)


class InternalDeploymentTests(unittest.TestCase):
    def setUp(self):
        blob = struct.pack(">I", 11) + b"ssh-ed25519" + struct.pack(">I", 32) + b"x" * 32
        self.key = "ssh-ed25519 " + base64.b64encode(blob).decode()
        self.uuid = "11111111-2222-3333-4444-555555555555"
        self.host = "192.0.2.10"
        pin = hashlib.sha256(f"{self.host}\n{self.key}\n{self.uuid}\n".encode()).hexdigest()
        target = mock.patch.object(deploy, "TARGET_PIN", pin)
        target.start()
        self.addCleanup(target.stop)

    def test_only_approved_identity_and_direct_ssh(self):
        deploy.validate_target(self.host, self.key, self.uuid)
        for host, key, uuid in [
            ("192.0.2.11", self.key, self.uuid),
            ("example.org", self.key, self.uuid),
            (self.host, "ssh-rsa invalid", self.uuid),
            (self.host, self.key, self.uuid.replace("1", "2")),
        ]:
            with self.assertRaises(ValueError):
                deploy.validate_target(host, key, uuid)
        args = deploy.ssh_command("known_hosts")
        self.assertEqual(args[1:5], ["-F", "/dev/null", "-p", "22"])
        for option in (
            "ProxyJump=none",
            "ProxyCommand=none",
            "StrictHostKeyChecking=yes",
            "ClearAllForwardings=yes",
            "PubkeyAuthentication=no",
        ):
            self.assertIn(option, args)

    def test_only_successful_upstream_master_build(self):
        run = {
            "head_repository": {"full_name": deploy.REPOSITORY},
            "head_branch": "master",
            "path": ".github/workflows/deploy-docs.yml",
            "event": "push",
            "head_sha": "a" * 40,
        }
        jobs = [{"name": "build", "conclusion": "success"}]
        deploy.check_run(run, jobs)
        for change in [
            {"head_repository": {"full_name": "fork/docs"}},
            {"head_branch": "test"},
            {"path": "other"},
            {"event": "pull_request"},
            {"head_sha": "abc"},
        ]:
            with self.assertRaises(ValueError):
                deploy.check_run({**run, **change}, jobs)
        with self.assertRaises(ValueError):
            deploy.check_run(run, [{"name": "build", "conclusion": "failure"}])

    def test_reject_invalid_digest_before_extracting(self):
        with tempfile.TemporaryDirectory() as folder:
            archive = Path(folder) / "payload.zip"
            archive.write_bytes(b"wrong data")
            with self.assertRaisesRegex(ValueError, "digest mismatch"):
                deploy.unpack({"digest": "sha256:" + "0" * 64}, archive, Path(folder))

    @unittest.skipUnless(sys.platform.startswith("linux"), "Linux renameat2")
    def test_failed_loopback_verification_restores_previous_site(self):
        with tempfile.TemporaryDirectory() as folder:
            base = Path(folder).resolve()
            root = base / "html"
            backup = base / "backup"
            slot = backup / "sample" / "site"
            for directory, version in [(root, "old"), (slot, "new")]:
                (directory / "old").mkdir(parents=True)
                (directory / "old" / "index.html").write_text("old")
                (directory / "versions.json").write_text('[{"version":"old"}]')
                (directory / version).mkdir(exist_ok=True)
                (directory / version / "index.html").write_text(version)
                (directory / "latest").symlink_to(version)
            identity = base / "uuid"
            identity.write_text(self.uuid)
            phase = {
                "id": "sample",
                "phase": "activate",
                "version": "new",
                "uuid": self.uuid,
                "prior": {"latest/index.html": deploy.sha256(root / "latest/index.html")},
                "checks": {"latest/index.html": deploy.sha256(slot / "latest/index.html")},
            }
            code = (
                deploy.REMOTE.replace(deploy.WEB_ROOT, str(root))
                .replace("/var/backups/ablestack-docs-deploy", str(backup))
                .replace("/sys/class/dmi/id/product_uuid", str(identity))
            )
            seen = []

            def response():
                current = (root / "latest/index.html").read_bytes()
                seen.append(current)
                return mock.Mock(status=503 if current == b"new" else 200, read=lambda: current)

            with (
                mock.patch.object(sys, "argv", ["-", json.dumps(phase)]),
                mock.patch("os.geteuid", return_value=0),
                mock.patch("subprocess.run", return_value=mock.Mock(returncode=1)),
                mock.patch("http.client.HTTPConnection") as http,
                self.assertRaisesRegex(SystemExit, "HTTP mismatch"),
            ):
                http.return_value.getresponse.side_effect = response
                helper = base / "vm.py"
                helper.write_text(code)
                runpy.run_path(str(helper))
            self.assertEqual(seen, [b"new", b"old"])
            self.assertEqual((root / "latest").readlink(), Path("old"))
            self.assertEqual((slot / "latest").readlink(), Path("new"))

    def make_archive(self, path, extra=None):
        with tarfile.open(path, "w:gz") as tar:
            for name, data in (
                ("index.html", b"redirect"),
                ("versions.json", b"[]"),
                ("v1/index.html", b"abcdef0"),
            ):
                member = tarfile.TarInfo(name)
                member.size = len(data)
                tar.addfile(member, io.BytesIO(data))
            alias = tarfile.TarInfo("latest")
            alias.type = tarfile.SYMTYPE
            alias.linkname = "v1"
            tar.addfile(alias)
            if extra:
                tar.addfile(extra)

    def test_versioned_payload_preserves_relative_latest_alias(self):
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            self.make_archive(root / "site.tgz")
            deploy.safe_extract(root / "site.tgz", root / "site")
            self.assertTrue((root / "site/latest").is_symlink())
            self.assertEqual((root / "site/latest/index.html").read_text(), "abcdef0")

    def test_archive_escapes_devices_and_absolute_links_are_rejected(self):
        for name, kind, link in (
            ("../escape", tarfile.DIRTYPE, ""),
            ("/escape", tarfile.DIRTYPE, ""),
            (".git", tarfile.DIRTYPE, ""),
            ("bad", tarfile.SYMTYPE, "/tmp/escape"),
            ("bad", tarfile.SYMTYPE, "../../escape"),
            ("bad", tarfile.LNKTYPE, "../escape"),
            ("bad", tarfile.FIFOTYPE, ""),
        ):
            with self.subTest(name=name, kind=kind), tempfile.TemporaryDirectory() as folder:
                root = Path(folder)
                member = tarfile.TarInfo(name)
                member.type, member.linkname = kind, link
                self.make_archive(root / "site.tgz", member)
                with self.assertRaises(ValueError):
                    deploy.safe_extract(root / "site.tgz", root / "site")

    def test_actions_only_produces_static_payload_and_release_draft(self):
        text = (ROOT / ".github/workflows/deploy-docs.yml").read_text(encoding="utf-8")
        jobs = yaml.load(text, Loader=yaml.BaseLoader)["jobs"]
        self.assertEqual(set(jobs), {"validate", "build", "release"})
        self.assertIn("needs.build.outputs.publish_site == 'true'", jobs["release"]["if"])
        self.assertIn("--draft", text)
        for forbidden in ("DOCS_DEPLOY_", "docs-production", "self-hosted", "--latest", "--clobber"):
            self.assertNotIn(forbidden, text)
        upload = next(
            step
            for step in jobs["build"]["steps"]
            if step.get("with", {}).get("name") == "docs-deploy-payload"
        )
        self.assertEqual(upload["with"]["path"], "docs-site.tar.gz")
        self.assertIn("publish_site == 'true'", upload["if"])
