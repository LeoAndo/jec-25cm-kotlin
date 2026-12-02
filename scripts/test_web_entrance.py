"""Webの版入口から日本語の単元・共通資料へ進めることを検証する。"""

import importlib.util
from html.parser import HTMLParser
from pathlib import Path
import unittest


spec = importlib.util.spec_from_file_location("web_entrance", Path(__file__).with_name("build-web-textbooks.py"))
web = importlib.util.module_from_spec(spec)
spec.loader.exec_module(web)


class Elements(HTMLParser):
    def __init__(self, source):
        super().__init__()
        self.elements = []
        self.feed(source)

    def handle_starttag(self, tag, attrs):
        self.elements.append((tag, dict(attrs)))


class WebEntranceTest(unittest.TestCase):
    version = "materials-2026.12.02-123456789abc"

    @staticmethod
    def document(language="ja", unit=1, *, current=False):
        number = (f'<div class="resources"><span aria-current="page">A{unit:02d}：Unit {unit}</span></div>'
                  if current else f'<span class="unit">{unit:02d}</span>')
        return (f'<html lang="{language}"><head><title>Unit {unit} — 教科書</title></head>'
                f'<body>{number}</body></html>').encode()

    def test_entrance_lists_japanese_units_and_guides_without_language_selection(self):
        source = web.release_portal(self.version, {
            "docs/one/index.html": self.document(),
            "docs/en/one/index.html": self.document("en"),
            "docs/common/help.html": self.document(),
            "docs/en/common/help.html": self.document("en"),
        })
        elements = Elements(source).elements
        self.assertFalse(any(tag in {"select", "option", "script"} or "hidden" in attrs for tag, attrs in elements))
        hrefs = [attrs["href"] for tag, attrs in elements if tag == "a"]
        self.assertEqual(["../../index.html", "docs/one/index.html", "docs/common/help.html"], hrefs)
        self.assertIn("言語は教科書の中で切り替えられます。", source)

    def test_current_and_legacy_unit_numbers_control_the_order(self):
        source = web.release_portal(self.version, {
            "docs/z/index.html": self.document(unit=1),
            "docs/a/index.html": self.document(unit=10, current=True),
            "docs/b/index.html": self.document(unit=2),
        })
        hrefs = [attrs["href"] for tag, attrs in Elements(source).elements
                 if tag == "a" and attrs["href"].startswith("docs/")]
        self.assertEqual(["docs/z/index.html", "docs/b/index.html", "docs/a/index.html"], hrefs)
        self.assertIn('<span class="web-unit-number">A01</span>', source)
        self.assertIn('<span class="web-unit-number">A10</span><span dir="auto">Unit 10</span>', source)

    def test_kotlin_console_precedes_android_units_and_keeps_labels(self):
        def document(unit):
            return (f'<html lang="ja"><head><title>{unit} — 教科書</title></head>'
                    f'<body><div class="resources"><span aria-current="page">{unit}：Lesson</span></div></body></html>').encode()
        source = web.release_portal(self.version, {
            "docs/android-two/index.html": document("A02"),
            "docs/console/index.html": document("K01"),
            "docs/android-one/index.html": document("A01"),
        })
        hrefs = [attrs["href"] for tag, attrs in Elements(source).elements
                 if tag == "a" and attrs["href"].startswith("docs/")]
        self.assertEqual(["docs/console/index.html", "docs/android-one/index.html", "docs/android-two/index.html"], hrefs)
        self.assertIn('<span class="web-unit-number">K01</span><span dir="auto">Lesson</span>', source)

    def test_progress_fallback_is_per_page_and_shared_across_languages(self):
        source = '<html><head></head><body><main>Text</main></body></html>'
        for path, slug in (("docs/common/setup.html", "common-setup"),
                           ("docs/ar/common/setup.html", "common-setup"),
                           ("docs/hello-kotlin/index.html", "hello-kotlin-index")):
            decorated = web.decorate(source, f"versions/{self.version}/{path}", self.version)
            self.assertIn(f'data-progress-key="web:{self.version}:jec-kotlin-{slug}-v1"', decorated)
            empty = web.decorate(source.replace("<body>", '<body data-progress-key="">'),
                                 f"versions/{self.version}/{path}", self.version)
            self.assertIn(f'data-progress-key="web:{self.version}:jec-kotlin-{slug}-v1"', empty)

    def test_missing_japanese_units_cannot_produce_an_empty_entrance(self):
        with self.assertRaisesRegex(ValueError, "日本語の単元"):
            web.release_portal(self.version, {"docs/en/one/index.html": self.document("en"),
                                              "docs/common/help.html": self.document()})

    def test_banner_returns_to_unit_selection_without_entrance_script(self):
        self.assertNotIn("entrance.js", web.portal("index.html", "教科書", "本文"))
        decorated = web.decorate(self.document().decode(), f"versions/{self.version}/docs/one/index.html", self.version)
        self.assertNotIn("entrance.js", decorated)
        self.assertIn('<a href="../../index.html">この版の単元を選ぶ</a>', decorated)


if __name__ == "__main__":
    unittest.main()
