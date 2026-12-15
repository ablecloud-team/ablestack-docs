"""Validate the local, versioned configuration reference without a running cluster."""
import json
from pathlib import Path
import unittest
from types import SimpleNamespace

from bs4 import BeautifulSoup
import yaml

from scripts.check_settings import check_snapshot
from scripts.settings_reference import GLOBAL, SCOPES, load_catalog, on_page_markdown

ROOT = Path(__file__).resolve().parents[1]
DOCS = ROOT / "docs" / "settings"
META, ROWS = load_catalog()
CONFIG = yaml.load((ROOT / "mkdocs.yml").read_text(encoding="utf-8"), Loader=yaml.BaseLoader)


def render(name):
    raw = (DOCS / (name + ".md")).read_text(encoding="utf-8")
    page = SimpleNamespace(file=SimpleNamespace(src_uri=f"settings/{name}.md"))
    return on_page_markdown(raw, page)


class SettingsTest(unittest.TestCase):
    def test_navigation(self):
        nav = {k: v for section in CONFIG["nav"] for k, v in section.items()}
        i = list(nav).index("릴리즈 노트")
        self.assertEqual(list(nav)[i:i+3], ["릴리즈 노트", "설정", "시작하기"])
        pages = {p.stem for p in DOCS.glob("*.md")}
        self.assertEqual(pages, set(META["titles"]) | {"index", "changes", "apply"})
        for page in pages:
            self.assertIn("settings/" + page + ".md", str(nav["설정"]))

    def test_unique_targets_and_parent_links(self):
        targets = set()
        for (area, key), r in ROWS.items():
            with self.subTest(key=key, area=area):
                target = (r["slug"], r["anchor"])
                self.assertNotIn(target, targets)
                targets.add(target)
                self.assertTrue(r["description"] and r["name"] and r["source"])
                if "parent" in r:
                    self.assertIn((area, r["parent"]), ROWS)
                if r["slug"] == "retired":
                    self.assertNotIn("dynamic", r)
                    continue
                self.assertTrue(r["type"] and r["default"] and r["allowed"])
                self.assertFalse(r["allowed"].startswith("!"))
                self.assertIsInstance(r["dynamic"], bool)
                if area == GLOBAL:
                    self.assertNotIn(key, META["internal"])
                    self.assertFalse(set(r["scope"]) - set(SCOPES) - {"Global"})
                elif r.get("tool"):
                    self.assertTrue(area.startswith(("/usr/local/bin/", "/etc/")))
                else:
                    self.assertTrue(area.startswith("/etc/"))
        for name in META["titles"]:
            text = render(name)
            self.assertEqual(text.count('class="cfg-entry"'),
                             sum(r["slug"] == name for r in ROWS.values()))

    def test_index_matches_detail_pages(self):
        for name in ["index", "changes"]:
            html = BeautifulSoup(render(name), "html.parser")
            index = json.loads(html.select_one(".cfg-data")["data-index"])
            links = {(row[0], row[-2], row[-1]) for row in index}
            self.assertEqual(len(links), len(index))
            self.assertEqual(links, {(r["key"], r["slug"], r["anchor"]) for r in ROWS.values()
                                     if name == "index" or r.get("change")})

    def test_distinct_scopes_and_execution_times(self):
        gpu = ROWS[GLOBAL, "gpu.kvm.live.migration.enabled"]
        self.assertEqual((gpu["scope"], gpu["dynamic"], gpu["default"]), (["Cluster"], True, "false"))
        host = "/etc/cloudstack/agent/agent.properties"
        self.assertEqual(ROWS[host, "guest.network.workers"]["allowed"], "1~4")
        self.assertEqual(ROWS[host, "stats.workers"]["default"], "2")
        self.assertIn("workers", ROWS[host, "stats.workers"]["description"])
        self.assertFalse(ROWS[host, "guest.network.workers"]["dynamic"])
        self.assertIn((GLOBAL, "ha.workers"), ROWS)
        self.assertIn((host, "ha.workers"), ROWS)
        self.assertEqual(ROWS[GLOBAL, "snapshot.backup.to.secondary"]["default"], "true")

    def test_metadata_diff_never_echoes_values(self):
        item = {"name": "gpu.kvm.live.migration.enabled", "isdynamic": False,
                "defaultvalue": "unexpected-example", "value": "not-for-output"}
        errors = check_snapshot({"settings": [item]}, list(ROWS.values()))
        self.assertEqual(len(errors), 2)
        self.assertNotIn("unexpected-example", str(errors))
        self.assertNotIn("not-for-output", str(errors))
        with self.assertRaises(ValueError):
            check_snapshot({"configuration": [item], "count": 2}, list(ROWS.values()))

    def test_reviewed_settings_distinguish_each_consumer(self):
        revised = [r for r in ROWS.values() if r.get("mode") and not r.get("tool")]
        self.assertGreaterEqual(len(revised), 103)
        for row in revised:
            self.assertTrue(row["apply"] and row["readers"], row["key"])
        self.assertEqual({r["key"] for r in revised if r["mode"] == "mixed"},
                         {"direct.agent.load.size", "incremental.snapshot.timeout", "vm.migrate.wait"})
        base = "/etc/ablestack/netbackup/"
        self.assertEqual(ROWS[base + "restore.conf", "NETBACKUP_STAGING_ROOT"]["mode"], "ignored")
        self.assertEqual(ROWS[base + "restore-watcher.conf", "NETBACKUP_STAGING_ROOT"]["mode"], "next")
        self.assertNotIn("조건 확인", render("index"))
        self.assertNotIn("조건 확인", render("changes"))

    def test_host_tools_and_paths(self):
        for d in ("hangctl", "ftctl", "v2k", "n2k"):
            items = [r for r in ROWS.values() if r.get("tool") == d]
            self.assertTrue(items)
            self.assertTrue(all(r["readers"] and r["context"] for r in items))
            self.assertIn("ablestack-qemu-exec-tools/blob/" + META["tools"], render(d))
        for flag in ("--jobs", "--chunk", "--coalesce-gap"):
            self.assertEqual(ROWS["/usr/local/bin/ablestack_n2k", flag]["mode"], "ignored")
            self.assertEqual(ROWS["/usr/local/bin/ablestack_v2k", flag]["mode"], "invocation")
        self.assertEqual(ROWS["/etc/ablestack/ablestack-vm-hangctl.conf",
                              "HANGCTL_AUTO_RECOVERY_ENABLED"]["default"], "0")
        self.assertEqual(ROWS["/etc/ablestack/ablestack-vm-ftctl.conf",
                              "FTCTL_DR_FULL_SEED_MAX_CONCURRENT"]["mode"], "scheduler")
