"""Video inventory, Mike-relative links and single-range media playback."""
import hashlib
from pathlib import Path
from types import SimpleNamespace
import unittest
from urllib.parse import urljoin

from bs4 import BeautifulSoup
import yaml

from scripts.serve_mike import byte_range
from scripts.video_guide import load_topics, render_guide


ROOT = Path(__file__).resolve().parents[1]
DOCS = ROOT / "docs"
MEDIA = DOCS / "video-guide" / "media"
CONFIG = yaml.load((ROOT / "mkdocs.yml").read_text(encoding="utf-8"), Loader=yaml.BaseLoader)


class VideoGuideTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.nav = {name: value for section in CONFIG["nav"] for name, value in section.items()}
        cls.files = [name for section in cls.nav["동영상 가이드"] for name in section.values()]
        cls.chapters = [Path(name).stem for name in cls.files[1:]]
        cls.topics = load_topics(DOCS, cls.chapters)
        cls.config = SimpleNamespace(nav=CONFIG["nav"], docs_dir=str(DOCS),
                                     extra={"release": {"version": "4.10 Europa"}})

    def test_navigation(self):
        self.assertEqual(list(self.nav)[-3:], ["레퍼런스 가이드", "API 가이드", "동영상 가이드"])
        self.assertNotIn("지식베이스", self.nav)
        self.assertTrue((DOCS / "troubleshooting/troubleshooting.md").is_file())
        self.assertEqual(self.files[0], "video-guide/index.md")
        self.assertEqual(len(self.chapters), 11)
        for name in self.files:
            self.assertIn("<!-- video-guide -->", (DOCS / name).read_text(encoding="utf-8"))

    def test_assets(self):
        clips = [clip for topic in self.topics.values() for clip in topic["clips"]]
        ids = {c["id"] for c in clips}
        self.assertEqual(len(self.topics), 76)
        self.assertEqual(len(clips), 90)
        self.assertEqual(len(ids), len(clips))
        pairs = [t for t in self.topics.values() if len(t["clips"]) > 1]
        self.assertEqual(len(pairs), 14)
        for pair in pairs:
            self.assertEqual({c["environment"] for c in pair["clips"]}, {"GFS2", "Glue"})
        for ext in (".mp4", ".webp"):
            self.assertEqual(ids, {p.stem for p in MEDIA.glob("*" + ext)})
        for clip in clips:
            with self.subTest(clip=clip["id"]):
                self.assertGreater(clip["seconds"], 0)
                with (MEDIA / (clip["id"] + ".mp4")).open("rb") as f:
                    self.assertEqual(f.read(8)[4:], b"ftyp")
                    f.seek(0)
                    h = hashlib.sha256()
                    for chunk in iter(lambda: f.read(1024 * 1024), b""):
                        h.update(chunk)
                    self.assertEqual(h.hexdigest(), clip["sha256"])
                self.assertEqual((MEDIA / (clip["id"] + ".webp")).read_bytes()[8:12], b"WEBP")

    def test_index_and_chapters_share_versioned_urls(self):
        refs = {c["id"]: t["section"] for t in self.topics.values() for c in t["clips"]}
        for slug in ["index", *self.chapters]:
            html = render_guide(slug, self.config)
            page = BeautifulSoup(html, "html.parser")
            options = page.select("a.vg-option")
            self.assertEqual({a["data-id"] for a in options},
                             {k for k, v in refs.items() if slug in ("index", v)})
            self.assertNotIn("nas.ablecloud.io", html)
            self.assertNotIn("Docs-Staging", html)
            for prefix in ("/latest/", "/4.10%20Europa/", "/"):
                base = prefix + "video-guide/"
                source = base if slug == "index" else base + slug + "/"
                for link in options:
                    name = link["data-id"]
                    self.assertEqual(urljoin(source, link["href"]), base + refs[name] + "/?v=" + name)
                    if slug != "index" and link["data-related-url"]:
                        target = urljoin(source, link["data-related-url"])
                        other = target.split("?v=")[1]
                        self.assertEqual(target, base + refs[other] + "/?v=" + other)
                for poster in page.select(".vg-art"):
                    url = poster["style"].split("url(")[1].rstrip(")")
                    self.assertTrue(urljoin(source, url).startswith(base + "media/"))

    def test_video_ranges(self):
        self.assertEqual(byte_range("bytes=0-0", 100), (0, 1))
        self.assertEqual(byte_range("bytes=80-110", 100), (80, 100))
        self.assertEqual(byte_range("bytes=20-", 100), (20, 100))
        self.assertEqual(byte_range("bytes=-15", 100), (85, 100))
        self.assertEqual(byte_range("bytes=-500", 100), (0, 100))
        for request in ("bytes=-0", "bytes=-", "bytes=100-", "bytes=70-60", "bytes=0-1,3-4"):
            self.assertIsNone(byte_range(request, 100))
