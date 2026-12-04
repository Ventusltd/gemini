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
