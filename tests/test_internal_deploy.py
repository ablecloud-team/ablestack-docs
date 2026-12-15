import base64
import importlib.util
import io
import json
from pathlib import Path
import struct
import tarfile
import tempfile
import unittest

import yaml

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location("internal_deploy", ROOT / "scripts/deploy_docs_internal.py")
deploy = importlib.util.module_from_spec(spec)
spec.loader.exec_module(deploy)


class InternalDeploymentTests(unittest.TestCase):
    def setUp(self):
        self.config = {"deploy_port": "22", "deploy_path": "/usr/share/nginx/html", "deploy_user": "root", "release_commit": "abcdef0", "verify_base_url": "https://docs.ablecloud.io"}
        blob = struct.pack(">I", 11) + b"ssh-ed25519" + struct.pack(">I", 32) + b"x" * 32
        self.key = "ssh-ed25519 " + base64.b64encode(blob).decode()
        self.uuid = "11111111-2222-3333-4444-555555555555"

    def test_private_management_target_and_pinned_key(self):
        deploy.validate_target(self.config, "172.16.0.237", self.key, self.uuid)
        deploy.validate_target(self.config, "10.10.21.103", self.key, self.uuid)

    def test_public_proxy_other_network_and_bad_key_are_rejected(self):
        for host in ("211.115.222.251", "172.16.0.9", "192.168.1.5", "::1", "example.org"):
            with self.subTest(host=host), self.assertRaises(ValueError):
                deploy.validate_target(self.config, host, self.key, self.uuid)
        with self.assertRaises(ValueError):
            deploy.validate_target(self.config, "172.16.0.237", "ssh-rsa invalid", self.uuid)

    def test_public_port_and_broad_filesystem_targets_are_rejected(self):
        for field, value in (("deploy_port", "10022"), ("deploy_path", "/"), ("deploy_path", "/usr/share/nginx/html/../"), ("deploy_user", "other"), ("release_commit", "$(id)"), ("verify_base_url", "http://172.16.0.1")):
            with self.subTest(field=field), self.assertRaises(ValueError):
                deploy.validate_target({**self.config, field: value}, "172.16.0.237", self.key, self.uuid)

    def make_archive(self, path, extra=None):
        with tarfile.open(path, "w:gz") as tar:
            for name, data in (("index.html", b"redirect"), ("versions.json", b"[]"), ("v1/index.html", b"abcdef0")):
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
        for name, kind, link in (("../escape", tarfile.DIRTYPE, ""), ("/escape", tarfile.DIRTYPE, ""), (".git", tarfile.DIRTYPE, ""), ("bad", tarfile.SYMTYPE, "/tmp/escape"), ("bad", tarfile.SYMTYPE, "../../escape"), ("bad", tarfile.LNKTYPE, "../escape"), ("bad", tarfile.FIFOTYPE, "")):
            with self.subTest(name=name, kind=kind), tempfile.TemporaryDirectory() as folder:
                root = Path(folder)
                member = tarfile.TarInfo(name)
                member.type, member.linkname = kind, link
                self.make_archive(root / "site.tgz", member)
                with self.assertRaises(ValueError):
                    deploy.safe_extract(root / "site.tgz", root / "site")

    def test_only_master_uses_restricted_runner_and_environment(self):
        workflow = yaml.load((ROOT / ".github/workflows/deploy-docs.yml").read_text(encoding="utf-8"), Loader=yaml.BaseLoader)
        jobs = workflow["jobs"]
        self.assertEqual(jobs["build"]["runs-on"], "ubuntu-24.04")
        self.assertEqual(jobs["deploy"]["runs-on"]["group"], "docs-production-deploy")
        self.assertEqual(jobs["deploy"]["environment"], "docs-production")
        self.assertIn("github.ref == 'refs/heads/master'", jobs["deploy"]["if"])
        self.assertIn("github.repository == 'ablecloud-team/ablestack-docs'", jobs["deploy"]["if"])
        self.assertEqual(jobs["release"]["runs-on"], "ubuntu-24.04")
        text = (ROOT / ".github/workflows/deploy-docs.yml").read_text(encoding="utf-8")
        self.assertNotIn("ssh-keyscan", text)
        self.assertIn("--retry-all-errors", text)
        config = yaml.safe_load((ROOT / ".github/docs-deploy.yml").read_text(encoding="utf-8"))
        self.assertEqual(config["deploy"]["port"], 22)
        self.assertEqual(config["deploy"]["host"], "")


if __name__ == "__main__":
    unittest.main()
