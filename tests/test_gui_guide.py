"""Keep GUI routes, exercise screenshots and links to the same Mike version."""
from collections import Counter
import json
from pathlib import Path
import re
import unittest
from urllib.parse import unquote, urlsplit

import yaml


ROOT = Path(__file__).resolve().parents[1]
DOCS = ROOT / "docs"


def documents(nodes):
    for entry in nodes:
        for value in entry.values():
            if isinstance(value, list):
                yield from documents(value)
            else:
                yield value


class GUIReferenceTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        config = yaml.load((ROOT / "mkdocs.yml").read_text("utf8"), Loader=yaml.BaseLoader)
        cls.menu = {name: section for node in config["nav"] for name, section in node.items()}
        cls.files = list(documents(cls.menu["GUI 가이드"]))
        cls.pages = {name: (DOCS / name).read_text("utf8") for name in cls.files}

    def test_gui_in_main_navigation(self):
        self.assertNotIn("관리 가이드", self.menu)
        self.assertEqual(list(self.menu)[-5:],
                         ["시작하기", "GUI 가이드", "레퍼런스 가이드", "API 가이드", "동영상 가이드"])
        self.assertEqual(self.files[0], "gui-guide/index.md")
        self.assertEqual(Counter(self.files), Counter(self.pages.keys()))
        self.assertTrue(all(n == 1 for n in Counter(self.files).values()))
        self.assertGreaterEqual(len(self.pages), 126)

    def test_capture_and_link_integrity(self):
        for path, text in self.pages.items():
            with self.subTest(path=path):
                self.assertIn("{ .gui-guide }", text)
                self.assertNotIn("조치가 필요한 경보", text)
                self.assertNotIn("10.10.31.", text)
                self.assertNotIn("10.10.32.", text)
                self.assertNotRegex(text, r"\*\*\s+\S[^*\n]*\*\*")
                images = re.findall(r"!\[([^\]]+)\]\(([^)]+)\)([^\n]*)", text)
                self.assertTrue(images)
                for alt, src, style in images:
                    self.assertIn(".gui-screen", style)
                    self.assertIn("assets/images/gui-europa/", src)
                    self.assertNotIn("vm-preview", src)
                    self.assertTrue(alt.strip())
                    target = ((DOCS / path).parent / src).resolve()
                    self.assertTrue(target.is_relative_to(DOCS.resolve()))
                    with target.open("rb") as stream:
                        self.assertEqual(stream.read(8), b"\x89PNG\r\n\x1a\n")
                for ref in re.findall(r"\]\(([^)]+)\)", text):
                    link = urlsplit(ref)
                    if not link.scheme and link.path:
                        self.assertTrue(((DOCS / path).parent / unquote(link.path)).is_file(), ref)

    def test_video_destinations(self):
        topics = json.loads((ROOT / "resources/video-guide.json").read_text("utf8"))
        for info in topics.values():
            if info["doc"].startswith("admin-guide/"):
                page = self.pages[info["doc"].rstrip("/") + ".md"]
                for clip in info["clips"]:
                    self.assertIn(f'{info["section"]}.md?v={clip["id"]}', page)

    def test_workflows(self):
        for i in range(1, 7):
            self.assertIn(f"deploy{i}.png", self.pages["gui-guide/europa-create.md"])
        for i in ("add-data", "volume-status", "volume-after", "detach-data", "volume-saved"):
            self.assertIn(i + ".png", self.pages["gui-guide/europa-data.md"])
        all_pages = "\n".join(self.pages.values())
        for i in range(16):
            self.assertIn("w%02d.png" % i, all_pages)

    def test_reference_tables(self):
        # Screens are conditional. Check the labels observed in the Europa UI,
        # including alternatives shown after changing a wizard selection.
        observed = json.loads((ROOT / "tests/gui_screen_labels.json").read_text("utf8"))

        def normalize(value):
            return re.sub(r"[\s·*：:]+", "", value)

        self.assertGreaterEqual(len(self.pages), 164)
        self.assertTrue(set(observed).issubset(self.pages))
        for path, text in self.pages.items():
            with self.subTest(path=path):
                table_width = 0
                required = set()
                for line in text.splitlines():
                    if not line.startswith("|"):
                        table_width = 0
                        continue
                    self.assertTrue(line.endswith("|"), line)
                    cells = [cell.strip() for cell in re.split(r"(?<!\\)\|", line[1:-1])]
                    if not table_width:
                        table_width = len(cells)
                    self.assertEqual(table_width, len(cells), line)
                    self.assertTrue(all(cells), line)
                    if len(cells) == 3 and ("필수" in cells[1] or "기본" in cells[1]):
                        required.add(normalize(cells[0]))
                self.assertIn("\n| --- | --- |", text)
                self.assertNotRegex(text, r"\[object Object\]|(?i:\bundefined\b)")
                page = normalize(text)
                for kind, labels in observed.get(path, {}).items():
                    for name in labels:
                        label = normalize(name)
                        self.assertTrue(label in page, f"{path} / {kind} / {name}")
                        if kind == "required":
                            self.assertTrue(any(label in field for field in required),
                                            f"{path} / {name}")
