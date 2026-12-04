import hashlib
import json
import pathlib
import unittest

class ManifestTests(unittest.TestCase):
    def test_published_artifacts(self):
        root = pathlib.Path(__file__).resolve().parents[1] / "docs"
        m = json.loads((root / "MANIFEST.json").read_text())
        self.assertGreaterEqual(len(m["artifacts"]), 8)
        seen = set()
        for a in m["artifacts"]:
            rel = a["pages_url"].removeprefix(m["pages_base_url"])
            self.assertNotIn(rel, seen)
            seen.add(rel)
            self.assertEqual(hashlib.sha256((root / rel).read_bytes()).hexdigest(), a["sha256"])
        self.assertIn("CONTEXT_BUNDLE.md", seen)
        self.assertIn("ACTIVE_TASKS.md", seen)
        self.assertIn("files/context/SOURCES.json", seen)
        self.assertIn(m["source_commit"], (root/"index.html").read_text())

    def test_static_directory(self):
        from html.parser import HTMLParser
        root = pathlib.Path(__file__).resolve().parents[1] / "docs"
        page = (root / "index.html").read_text()
        class Links(HTMLParser):
            def __init__(self):
                super().__init__()
                self.links = []
                self.tags = []
            def handle_starttag(self, tag, attrs):
                self.tags.append(tag)
                self.links.extend(v for k, v in attrs if k == "href")
        parser = Links()
        parser.feed(page)
        self.assertNotIn("script", parser.tags)
        self.assertNotIn("@@", page)
        self.assertIn("GLOBALGRID2050 / GEMINI", page)
        self.assertIn("Genome Spider", page)
        self.assertIn("assets/globalgrid2050.css", parser.links)
        self.assertIn("assets/gemini.css", parser.links)
        for href in parser.links:
            if not href.startswith(("https://", "#")):
                self.assertTrue((root / href).is_file(), href)

    def test_static_homepage(self):
        from html.parser import HTMLParser
        root = pathlib.Path(__file__).resolve().parents[1] / "docs"
        class Links(HTMLParser):
            def __init__(self):
                super().__init__()
                self.local = []
            def handle_starttag(self, tag, attrs):
                self_test.assertNotEqual(tag, "script")
                for name, value in attrs:
                    if name in ("href", "src") and value and "://" not in value and not value.startswith("#"):
                        self.local.append(value)
        self_test = self
        parser = Links()
        home = (root/"index.html").read_text()
        parser.feed(home)
        for path in parser.local:
            self.assertTrue((root/path).is_file(), path)
        for path in ("MANIFEST.json","CONTEXT_BUNDLE.md","ACTIVE_TASKS.md","assets/globalgrid2050.css","assets/gemini.css"):
            self.assertIn(path, parser.local)
        self.assertIn("GLOBALGRID2050 / GEMINI", home)
        self.assertIn("class=\"stories\"", home)
        self.assertIn("class=\"title\"", home)
