import hashlib
import subprocess
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from scripts import docs_release_assets as assets


class ReleaseAssetTests(unittest.TestCase):
    def test_strict_github_limit(self):
        name = "nginx.tar.gz"
        self.assertEqual(assets.layout(name, 2**31 - 1), [name])
        for size in (2**31, 2**31 + 1):
            self.assertEqual(assets.layout(name, size), [name + ".part01", name + ".part02"])
        self.assertEqual(assets.PART_SIZE, 1800 * 1024**2)
        self.assertEqual(len(assets.layout(name, 2 * assets.PART_SIZE)), 2)
        self.assertEqual(len(assets.layout(name, 2 * assets.PART_SIZE + 1)), 3)
        for name in ("../nginx.tar.gz", "bad name.tar.gz", "$(id).tar.gz"):
            with self.assertRaises(ValueError):
                assets.layout(name, 1)
        with self.assertRaises(ValueError):
            assets.layout("nginx.tar.gz", 0)

    def test_release_commands_round_trip_and_detect_bad_data(self):
        with patch.object(assets, "LIMIT", 10), patch.object(assets, "PART_SIZE", 7):
            for size, count in [(9, 1), (10, 2), (14, 2), (15, 3), (80, 12)]:
                with self.subTest(size=size), tempfile.TemporaryDirectory() as tmp:
                    src = Path(tmp) / "nginx.tar.gz"
                    data = bytes(range(size))
                    src.write_bytes(data)
                    dst = Path(tmp) / "assets"
                    names = assets.prepare(src, dst)
                    self.assertEqual(len(names), count)
                    self.assertEqual(names, sorted(names))
                    self.assertTrue(all((dst / name).stat().st_size < 10 for name in names))
                    self.assertEqual(b"".join((dst / n).read_bytes() for n in names), data)
                    checks = (dst / "SHA256SUMS").read_text()
                    self.assertEqual(len(checks.splitlines()), count + int(count > 1))
                    self.assertIn(hashlib.sha256(data).hexdigest() + "  nginx.tar.gz", checks)
                    notes = assets.instructions(src.name, names, ["nginx:version", "nginx:latest"])
                    self.assertEqual("cat " in notes, count > 1)
                    self.assertLess(notes.index("sha256sum -c"), notes.index("docker load"))
                    if not Path("/bin/bash").exists():
                        continue
                    script = notes.split("```bash\n")[1].split("```")[0]
                    command = ["bash", "-c", "docker() { echo called >> runs; }\n" + script]
                    subprocess.run(command, cwd=dst, capture_output=True, check=True)
                    self.assertEqual((dst / src.name).read_bytes(), data)
                    (dst / names[-1]).write_bytes(b"bad")
                    result = subprocess.run(command, cwd=dst, capture_output=True, check=False)
                    self.assertNotEqual(result.returncode, 0)
                    self.assertEqual((dst / "runs").read_text().splitlines(), ["called", "called"])

    def test_only_complete_matching_drafts_can_resume(self):
        asset = {"name": "part01", "state": "uploaded", "size": 3, "digest": "sha256:abc"}
        draft = {"draft": True, "tag_name": "v1", "target_commitish": "head", "assets": [asset]}
        wanted = {"part01": (3, "sha256:abc"), "part02": (1, "sha256:def")}
        self.assertEqual(assets.missing_assets(draft, "v1", "head", wanted), ["part02"])
        for change in [{"draft": False}, {"tag_name": "v2"}, {"target_commitish": "different"}]:
            with self.assertRaises(ValueError):
                assets.missing_assets({**draft, **change}, "v1", "head", wanted)
        for field in ("name", "digest", "size", "state"):
            with self.assertRaises(ValueError):
                assets.missing_assets(
                    {**draft, "assets": [{**asset, field: None}]}, "v1", "head", wanted
                )
