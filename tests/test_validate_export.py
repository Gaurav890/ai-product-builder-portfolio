import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

SCRIPT = Path(__file__).resolve().parents[1] / "skills" / "ai-product-builder-portfolio" / "scripts" / "validate_export.py"

class ExportValidationTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.public = Path(self.temp.name) / "public"
        self.public.mkdir()
        (self.public / "assets").mkdir()
        (self.public / "case-study.md").write_text("# Test fixture", encoding="utf-8")
        self.data = {
            "schema_version": 1, "slug": "test-project", "title": "Test project",
            "subtitle": "Fixture", "summary": "Fixture", "stage": "Prototype",
            "role": "Builder", "timeframe": None, "tags": [], "metrics": [],
            "links": [], "case_study_path": "case-study.md",
            "hero": None, "gallery": [], "demo": None
        }

    def tearDown(self):
        self.temp.cleanup()

    def validate(self):
        (self.public / "project.json").write_text(json.dumps(self.data), encoding="utf-8")
        return subprocess.run([sys.executable, str(SCRIPT), str(self.public)], capture_output=True, text=True)

    def test_text_only_export(self):
        result = self.validate()
        self.assertEqual(result.returncode, 0, result.stdout)

    def test_relative_media_paths(self):
        # These are nonempty structural fixtures, not valid or playable media.
        (self.public / "assets" / "shot.png").write_bytes(b"fixture")
        (self.public / "assets" / "demo.webm").write_bytes(b"fixture")
        image = {"path": "assets/shot.png", "kind": "screenshot", "caption": "Fixture", "alt": "Fixture", "source": "test"}
        self.data["hero"] = image
        self.data["gallery"] = [image]
        self.data["demo"] = {"kind": "local", "path": "assets/demo.webm", "caption": "Fixture", "poster_path": None}
        result = self.validate()
        self.assertEqual(result.returncode, 0, result.stdout)

    def test_missing_media(self):
        self.data["demo"] = {"kind": "local", "path": "assets/missing.mp4", "caption": "Fixture", "poster_path": None}
        result = self.validate()
        self.assertEqual(result.returncode, 1)
        self.assertIn("missing or empty file", result.stdout)

    def test_path_traversal(self):
        self.data["case_study_path"] = "../private/review.md"
        result = self.validate()
        self.assertEqual(result.returncode, 1)
        self.assertIn("path must stay within public", result.stdout)

    def test_invalid_link(self):
        self.data["links"] = [{"label": "Demo", "url": "http://example.com"}]
        self.assertEqual(self.validate().returncode, 1)

    def test_malformed_kind(self):
        self.data["hero"] = {"path": "assets/shot.png", "kind": {}, "caption": "Fixture", "alt": "Fixture", "source": "test"}
        self.assertEqual(self.validate().returncode, 1)

if __name__ == "__main__":
    unittest.main()
