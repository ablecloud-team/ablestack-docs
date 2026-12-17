"""Check the Europa lab sequence and its local assets."""
from pathlib import Path
import re
import unittest

import yaml


ROOT = Path(__file__).resolve().parents[1]
DOCS = ROOT / "docs"


class PracticeGuideTests(unittest.TestCase):
    def test_lab_navigation_and_steps(self):
        config = yaml.load((ROOT / "mkdocs.yml").read_text("utf8"), Loader=yaml.BaseLoader)
        nav = {k: v for section in config["nav"] for k, v in section.items()}
        self.assertNotIn("레퍼런스 가이드", nav)
        intro, *topics, rac = nav["활용 가이드"]
        self.assertEqual(list(rac.values()), ["practice/rac26.md"])
        self.assertEqual(list(intro.values()), ["practice/index.md"])
        self.assertEqual(len(topics), 12)
        index = (DOCS / "practice/index.md").read_text("utf8")
        seen = set()
        for number, topic in enumerate(topics, 1):
            for order, entry in enumerate(next(iter(topic.values())), 1):
                title, path = next(iter(entry.items()))
                self.assertEqual(path, f"practice/{number:02}-{order}.md")
                self.assertIn(f"]({Path(path).name})", index)
                seen.add(path)
                text = (DOCS / path).read_text("utf8")
                with self.subTest(path=path):
                    self.assertIn("# " + title, text)
                    steps = re.findall(r"^(?:### |\*\*)(\d+)\.(?:\*\*)? ", text, re.M)
                    self.assertGreaterEqual(len(steps), 8)
                    self.assertEqual(list(map(int, steps)), list(range(1, len(steps) + 1)))
                    for heading in ("시작 전 확인", "결과 확인", "예상과 다를 때", "실습 자원 정리"):
                        self.assertIn("## " + heading, text)
                    self.assertIn("검증 범위", text)
                    self.assertNotIn("조치가 필요한 경보", text)
                    self.assertNotIn("client_configuration_token_2026", text)
                    self.assertEqual(text.count("```") % 2, 0)
                    self.assertNotRegex(text, r"10\.10\.(?:21|22|31|32)\.|192\.168\.1\.110")
                    self.assertGreaterEqual(text.count(".gui-screen"), 2)
                    for ref in re.findall(r"\]\(([^)]+)\)", text):
                        if not ref.startswith("https://"):
                            target = (DOCS / path).parent / ref.split("#")[0]
                            self.assertTrue(target.is_file(), ref)
        self.assertEqual(len(seen), 42)

    def test_rac_supplement(self):
        practice = DOCS / "practice"
        self.assertIn("](rac26.md)", (practice / "index.md").read_text("utf8"))
        text = (practice / "rac26.md").read_text("utf8")
        numbers = re.findall(r"^### (\d+)\. ", text, re.M)
        self.assertGreaterEqual(len(numbers), 21)
        self.assertEqual(list(map(int, numbers)), list(range(1, len(numbers) + 1)))
        for term in ("검증 범위", "실습 자원 정리", "createSharedVolumeReference", "crsctl", "LABPDB"):
            self.assertIn(term, text)
        self.assertEqual(text.count("```") % 2, 0)
        for path in re.findall(r"\]\(([^)]+)\)", text):
            if not path.startswith("https://"):
                self.assertTrue((practice / path).is_file(), path)
