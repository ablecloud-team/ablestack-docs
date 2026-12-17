"""Offline checks for API documentation, coverage and sample safety."""
import base64
import hashlib
import hmac
import importlib.util
import io
import json
from pathlib import Path
import unittest
from unittest.mock import patch
from zipfile import ZipFile

import yaml

from scripts.api_guide import bundle, FILES, EXAMPLES

ROOT = Path(__file__).resolve().parents[1]
GUIDE = ROOT / "docs/api-guide"
spec = importlib.util.spec_from_file_location("mold_example", EXAMPLES / "mold.py")
client = importlib.util.module_from_spec(spec)
spec.loader.exec_module(client)


class GuideTests(unittest.TestCase):
    def test_navigation(self):
        config = yaml.load((ROOT / "mkdocs.yml").read_text("utf-8"), Loader=yaml.BaseLoader)
        nav = {name: pages for item in config["nav"] for name, pages in item.items()}
        self.assertEqual(list(nav)[-3:], ["레퍼런스 가이드", "API 가이드", "동영상 가이드"])
        entries = [ROOT / "docs" / p for section in nav["API 가이드"] for p in section.values()]
        self.assertEqual(len(entries), 11)
        self.assertEqual(set(entries), set(GUIDE.glob("*.md")))
        for p in entries:
            self.assertIn("{ .api-guide }", p.read_text("utf-8"))

    def test_bundle(self):
        with ZipFile(io.BytesIO(bundle())) as archive:
            self.assertEqual(archive.namelist(), ["europa-api/" + n for n in FILES])
            for name in FILES:
                content = archive.read("europa-api/" + name)
                self.assertEqual(content, (EXAMPLES / name).read_bytes().replace(b"\r\n", b"\n"))
                self.assertNotIn(b"10.10.31.", content)
                self.assertNotIn(b"BEGIN PRIVATE KEY", content)

    def test_catalog(self):
        data = json.loads((GUIDE / "catalog.json").read_text("utf-8"))
        commands = data["commands"]
        self.assertEqual(len(commands), 1318)
        self.assertEqual(sum(v[0]["observed"] if "observed" in v[0] else 0
                             for v in commands.values()), 1139)
        for name, variants in commands.items():
            self.assertRegex(name, r"^\w+$")
            for v in variants:
                self.assertIn(v["method"], ("GET", "POST"))
                self.assertTrue(data["responses"][v["response"]])
                self.assertTrue(v["path"].endswith(".java"))
                self.assertNotIn("/simulator/", v["path"])
                self.assertNotIn("/desktop-service/", v["path"])
        self.assertIn("page", commands["listVirtualMachines"][0]["params"])
        self.assertTrue(commands["createTags"][0]["asynchronous"])
        self.assertTrue(commands["listVirtualMachineProcesses"][0]["params"]["snapshotid"][1])
        self.assertFalse(commands["listDrPlans"][0].get("observed"))

    def test_signing(self):
        raw = "command=listvirtualmachines&keyword=%ed%95%9c%20%2b%7e*%2f"
        secret = bytes(range(32))
        digest = base64.b64encode(hmac.digest(secret, raw.encode(), hashlib.sha256)).decode()
        self.assertEqual(client.sign({"keyword": "한 +~*/", "command": "listVirtualMachines"},
                                     secret.decode("ascii")), digest)

    def test_read_only_cli(self):
        with self.assertRaises(ValueError):
            client.query("destroyVirtualMachine")
        with self.assertRaises(ValueError):
            client.query("listZones", APIKEY="override")

    def test_jobs(self):
        with patch.object(client, "query", side_effect=[{"jobstatus": 0}, {"jobstatus": 1, "jobresult": {"success": True}}]), \
                patch.object(client.time, "sleep"):
            self.assertEqual(client.wait_job("test"), {"success": True})
        with patch.object(client, "query", return_value={"jobstatus": 2}):
            with self.assertRaises(RuntimeError):
                client.wait_job("test")
        with self.assertRaises(TimeoutError):
            client.wait_job("test", 0)

    def test_pagination(self):
        vm = {"id": "u1", "name": "db", "state": "Running"}
        with patch.object(client, "query", side_effect=[
            {"virtualmachine": [vm]}, {"virtualmachine": [vm, dict(vm, id="u2")]}, {}
        ]) as api, patch("builtins.print") as out:
            client.inventory("zone")
            self.assertEqual([c.kwargs["page"] for c in api.call_args_list], ["1", "2", "3"])
            self.assertEqual(out.call_count, 2)
