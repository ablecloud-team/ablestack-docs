"""Check the Europa architecture sources with the site's Markdown settings."""
from pathlib import Path
import re
import unittest
from xml.etree import ElementTree

from markdown import Markdown
import yaml


ROOT = Path(__file__).resolve().parents[1]
DOCS = ROOT / "docs"
CONFIG = yaml.load((ROOT / "mkdocs.yml").read_text(encoding="utf-8"), Loader=yaml.BaseLoader)
SECTIONS = next(item["아키텍처"] for item in CONFIG["nav"] if "아키텍처" in item)
PAGES = [next(iter(item.values())) for section in SECTIONS
         for item in next(iter(section.values()))]


class ArchitectureTests(unittest.TestCase):
    def test_navigation(self):
        self.assertEqual(len(PAGES), len(set(PAGES)))
        excluded = CONFIG["exclude_docs"].splitlines()
        published = {p.relative_to(DOCS).as_posix() for p in (DOCS / "architecture").glob("*.md")
                     if "/" + p.relative_to(DOCS).as_posix() not in excluded}
        self.assertEqual(set(PAGES), published)

    def test_korean_emphasis(self):
        key = "pymdownx.betterem"
        opts = next(e[key] for e in CONFIG["markdown_extensions"] if isinstance(e, dict) and key in e)
        md = Markdown(extensions=[key], extension_configs={key: opts})
        self.assertIn("<strong>조합</strong>이", md.convert("**조합**이 필요합니다."))
        for page in PAGES:
            with self.subTest(page=page):
                source = (DOCS / page).read_text(encoding="utf-8")
                self.assertNotRegex(source, r"\{g\d+\s|\[\[\d+|@fig\b")
                for line in source.splitlines():
                    if "**" in line and not line.startswith("    "):
                        self.assertNotIn("**", md.reset().convert(line))

    def test_diagrams(self):
        namespace = {"svg": "http://www.w3.org/2000/svg"}
        for page in PAGES:
            with self.subTest(page=page):
                source = (DOCS / page).read_text(encoding="utf-8")
                figures = re.findall(r"^!\[([^\]]+)\]\(([^)]+\.svg)\)\{ \.architecture-figure \}", source, re.M)
                self.assertTrue(figures)
                for alt, relative in figures:
                    svg = ElementTree.parse((DOCS / page).parent / relative)
                    self.assertEqual(alt, svg.findtext("svg:title", namespaces=namespace))
                    self.assertIn("prefers-color-scheme: dark", svg.findtext("svg:style", namespaces=namespace))
