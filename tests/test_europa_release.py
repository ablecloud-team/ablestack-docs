"""Release-scope checks without a running Mold or an external network."""
from pathlib import Path
import re
from tempfile import TemporaryDirectory
import unittest

from markdown import Markdown
from mkdocs.structure.files import File, Files
from types import SimpleNamespace
import yaml

from scripts.europa_scope import ANCHORS, menu_pages, on_files, on_post_build, on_post_page


ROOT = Path(__file__).resolve().parents[1]
DOCS = ROOT / "docs"
CONFIG = yaml.load((ROOT / "mkdocs.yml").read_text("utf8"), Loader=yaml.BaseLoader)


class EuropaReleaseTests(unittest.TestCase):
    def test_getting_started_bookmarks(self):
        self.assertTrue(ANCHORS.keys() <= set(menu_pages(CONFIG["nav"])))
        for name, groups in ANCHORS.items():
            with self.subTest(page=name):
                page = SimpleNamespace(file=SimpleNamespace(src_uri=name))
                headings = "".join(f'<h2 id="{key}">Section</h2>' for key in groups)
                output = on_post_page(headings, page)
                ids = re.findall(r'\bid="([^"]+)"', output)
                self.assertEqual(len(ids), len(set(ids)))
                self.assertEqual(set(ids), set(groups).union(*groups.values()))
                with self.assertRaises(ValueError):
                    on_post_page("", page)

    def test_mike_selector_is_only_removed_from_print_copy(self):
        html = '<script id="__config" type="application/json">{"version":{"provider":"mike"},"base":".."}</script>'
        page = SimpleNamespace(file=SimpleNamespace(src_uri="index.md"), formats={"pdf": {}}, html=html)
        self.assertEqual(on_post_page(html, page), html)
        self.assertNotIn("mike", page.html)
        self.assertIn('"base": ".."', page.html)

    def test_retired_filesystem_pages_explain_storage_change(self):
        with TemporaryDirectory() as tmp:
            root = Path(tmp) / "getting-started"
            root.mkdir()
            (root / "index.html").write_text("start")
            on_post_build({"site_dir": tmp})
            for name in ("overview", "cube", "glue", "mold", "wall"):
                html = (root / f"install-guide-hci-filesystem-{name}/index.html").read_text("utf8")
                self.assertIn("noindex", html)
                self.assertIn("Glue RBD", html)
                self.assertIn('href="../"', html)
                self.assertNotIn("http-equiv", html)

    def test_time_server_labels_are_not_issue_numbers(self):
        for name in ("cube-cluster", "general-virtualization-cube", "standalone-cube"):
            source = (DOCS / f"getting-started/install-guide-{name}.md").read_text("utf8")
            html = Markdown(extensions=["pymdownx.magiclink"]).convert(source)
            self.assertNotRegex(html, r'/issues/[12]"')
            self.assertIn("<code>시간서버 #1</code>", html)

    def test_publish_only_menu_pages_and_referenced_images(self):
        config = SimpleNamespace(nav=[{"Docs": [{"Home": "index.md"}]}])
        files = Files([])
        for path in ("index.md", "retired.md", "assets/images/old.png",
                     "assets/images/keep.png", "assets/images/foo bar.png",
                     "assets/images/white-logo-ablestack.png", "examples/check.py"):
            file = File(path, str(DOCS), "site", True)
            if path == "index.md":
                file.content_string = "![ok](assets/images/keep.png) ![ok](assets/images/foo%20bar.png)"
            files.append(file)
        published = {f.src_uri for f in on_files(files, config)}
        self.assertEqual(published, {
            "index.md", "assets/images/keep.png", "assets/images/foo bar.png",
            "assets/images/white-logo-ablestack.png", "examples/check.py",
        })

    def test_public_guides_have_no_private_key_blocks_or_raw_fixture_markers(self):
        exclusions = {"시작하기", "동영상 가이드"}
        for topic in CONFIG["nav"]:
            for title, section in topic.items():
                if title in exclusions:
                    continue
                for page in menu_pages(section):
                    with self.subTest(page=page):
                        text = (DOCS / page).read_text("utf8")
                        self.assertFalse(re.search(r"-----BEGIN (?:[A-Z]+ )*PRIVATE KEY-----", text))
                        self.assertFalse(re.search(r"^@gpu-[a-z-]+\s", text, re.M))

    def test_hsm_protocol_is_literal(self):
        source = (DOCS / "admin-guide/mold/europa-hsm.md").read_text("utf8")
        options = next(x["pymdownx.magiclink"] for x in CONFIG["markdown_extensions"]
                       if isinstance(x, dict) and "pymdownx.magiclink" in x)
        renderer = Markdown(extensions=["tables", "pymdownx.magiclink"],
                            extension_configs={"pymdownx.magiclink": options})
        html = renderer.convert(source)
        self.assertIn("<code>PKCS#11</code>", html)
        self.assertNotIn("PKCS/issues/11", html)
