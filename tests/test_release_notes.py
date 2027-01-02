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
        europa, *previous = NAV[index]["릴리즈 노트"]
        self.assertEqual(europa, {"4.10 Europa": [
            {"주요 변경 사항": "releaseNote/release-europa.md"},
            {"호환성 정보": [{"게스트 운영체제 호환성": "releaseNote/guest-compatibility.md"}]},
        ]})
        pages = [next(iter(item.values())) for item in previous]
        self.assertEqual(pages[0], "releaseNote/release-diplo.md")
        for page in pages:
            self.assertTrue((ROOT / "docs" / page).is_file(), page)

    def test_compatibility_covers_each_golden_image(self):
        page = release_page("guest-compatibility.md")
        self.assertTrue(release_page("release-europa.md").select_one(
            'a[href="guest-compatibility.md"]'))
        golden = ROOT / "docs" / "practice" / "golden"
        guides = sorted(path.name for path in golden.glob("*.md"))
        self.assertEqual(len(guides), 41)
        links = page.select('td a[href^="../practice/golden/"]')
        self.assertEqual(sorted(Path(link["href"]).name for link in links), guides)
        for link in links:
            guide = golden / Path(link["href"]).name
            anchor = link.find_previous("h3")["id"]
            self.assertIn(f"../../releaseNote/guest-compatibility.md#{anchor}",
                          guide.read_text(encoding="utf-8"), guide.name)
        for section in ("network", "process"):
            table = page.find(id=section).find_next("th", string="운영체제").find_parent("table")
            labels = [os_name for cell in table.select("tbody tr td:first-child")
                      for os_name in cell.get_text(strip=True).split(" · ")]
            self.assertCountEqual(labels, [link.get_text(strip=True) for link in links])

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
