import base64
import importlib.util
import io
import json
from pathlib import Path
import struct
import tarfile
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location("internal_deploy", ROOT / "scripts/deploy_docs_internal.py")
deploy = importlib.util.module_from_spec(spec)
spec.loader.exec_module(deploy)


class InternalDeploymentTests(unittest.TestCase):
    def setUp(self):
        blob = struct.pack(">I", 11) + b"ssh-ed25519" + struct.pack(">I", 32) + b"x" * 32
        self.key = "ssh-ed25519 " + base64.b64encode(blob).decode()
        self.uuid = "11111111-2222-3333-4444-555555555555"

    def test_private_management_target_and_pinned_key(self):
        deploy.validate_target("172.16.0.237", self.key, self.uuid)
        deploy.validate_target("10.10.21.103", self.key, self.uuid)

    def test_public_proxy_other_network_and_bad_key_are_rejected(self):
        for host in ("211.115.222.251", "172.16.0.9", "192.168.1.5", "::1", "example.org"):
            with self.subTest(host=host), self.assertRaises(ValueError):
                deploy.validate_target(host, self.key, self.uuid)
        with self.assertRaises(ValueError):
            deploy.validate_target("172.16.0.237", "ssh-rsa invalid", self.uuid)

    def make_archive(self, path, *, extra=None, omit=None):
        versions = [{"version": version} for version in ("4.0 Diplo", *deploy.ARCHIVES)]
        files = {
            "index.html": b"redirect",
            "release.json": b'{"commit": "abcdef0"}',
            "versions.json": json.dumps(versions).encode(),
            "latest/index.html": b"document",
            "latest/index.pdf": b"%PDF-fixture",
            "4.0 Diplo/index.html": b"document redirect",
            "4.0 Diplo/index.pdf": b"%PDF-fixture",
            "pagefind/pagefind.js": b"index",
            "sitemap.xml": b"<urlset />",
        }
        with tarfile.open(path, "w:gz") as tar:
            for name, data in files.items():
                if name == omit:
                    continue
                member = tarfile.TarInfo(name)
                member.size = len(data)
                tar.addfile(member, io.BytesIO(data))
            if extra:
                tar.addfile(extra)

    def test_versioned_payload_accepts_hardlinked_pdf_alias(self):
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            alias = tarfile.TarInfo("4.0 Diplo/index.pdf")
            alias.type = tarfile.LNKTYPE
            alias.linkname = "latest/index.pdf"
            self.make_archive(root / "site.tgz", extra=alias, omit=alias.name)
            deploy.safe_extract(root / "site.tgz", root / "site")
            self.assertTrue((root / "site/4.0 Diplo/index.pdf").samefile(root / "site/latest/index.pdf"))

    def test_incomplete_payload_is_rejected(self):
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            self.make_archive(root / "site.tgz", omit="latest/index.pdf")
            with self.assertRaisesRegex(ValueError, "Incomplete Docusaurus site"):
                deploy.safe_extract(root / "site.tgz", root / "site")

    def test_archive_escapes_devices_and_absolute_links_are_rejected(self):
        for name, kind, link in (("../escape", tarfile.DIRTYPE, ""), ("/escape", tarfile.DIRTYPE, ""), (".git", tarfile.DIRTYPE, ""), ("bad", tarfile.SYMTYPE, "/tmp/escape"), ("bad", tarfile.SYMTYPE, "../../escape"), ("bad", tarfile.LNKTYPE, "../escape"), ("bad", tarfile.FIFOTYPE, "")):
            with self.subTest(name=name, kind=kind), tempfile.TemporaryDirectory() as folder:
                root = Path(folder)
                member = tarfile.TarInfo(name)
                member.type, member.linkname = kind, link
                self.make_archive(root / "site.tgz", extra=member)
                with self.assertRaises(ValueError):
                    deploy.safe_extract(root / "site.tgz", root / "site")


if __name__ == "__main__":
    unittest.main()
