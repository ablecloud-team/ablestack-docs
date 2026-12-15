"""Navigation and comparison links used when switching between editions."""
from pathlib import Path
import unittest
from urllib.parse import unquote, urlsplit

from bs4 import BeautifulSoup
from markdown import markdown
import yaml


ROOT = Path(__file__).resolve().parents[1]
NAV = yaml.load((ROOT / "mkdocs.yml").read_text(encoding="utf-8"), Loader=yaml.BaseLoader)["nav"]


def release_page(filename):
    source = (ROOT / "docs" / "releaseNote" / filename).read_text(encoding="utf-8")
    return BeautifulSoup(markdown(source, extensions=["meta", "attr_list", "tables", "toc"]), "html.parser")


class ReleaseNotesTests(unittest.TestCase):
    def test_menu_order_and_default_page(self):
        titles = [next(iter(item)) for item in NAV]
        self.assertEqual(titles.count("릴리즈 노트"), 1)
        index = titles.index("아키텍처") + 1
        self.assertEqual(titles[index:index + 3], ["릴리즈 노트", "설정", "시작하기"])
        pages = [next(iter(item.values())) for item in NAV[index]["릴리즈 노트"]]
        self.assertEqual(pages[:2], ["releaseNote/release-europa.md", "releaseNote/release-diplo.md"])
        for page in pages:
            self.assertTrue((ROOT / "docs" / page).is_file(), page)

    def test_comparison_and_catalog_references(self):
        europa = release_page("release-europa.md")
        diplo = release_page("release-diplo.md")
        self.assertTrue(europa.select_one("h1.release-note"))
        self.assertTrue(diplo.select_one("h1.diplo-catalog"))
        for page, other, filename in [(europa, diplo, "release-diplo.md"),
                                      (diplo, europa, "release-europa.md")]:
            self.assertTrue(page.select_one(f'a[href^="{filename}"]'))
            for link in page.select("a[href]"):
                url = urlsplit(link["href"])
                if url.fragment and url.path in ("", filename):
                    target = other if url.path else page
                    self.assertIsNotNone(target.find(id=url.fragment), link["href"])

    def test_diplo_guides_stay_on_the_archived_version(self):
        catalog = release_page("release-diplo.md")
        guides = catalog.select('a[href^="https://docs.ablecloud.io/"]')
        self.assertTrue(guides)
        for link in guides:
            self.assertTrue(unquote(urlsplit(link["href"]).path).startswith("/4.0 Diplo/"), link["href"])
