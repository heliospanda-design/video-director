"""Offline checks, using only synthetic inputs and the bundled sample."""
import contextlib
import io
import json
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import review

EXAMPLE = ROOT / "examples" / "planter"
SOURCE = EXAMPLE / "review.json"


class ReviewTest(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.base = Path(temp.name) / "project"
        self.base.mkdir()
        self.source = self.base / "review.json"
        self.data = json.loads(SOURCE.read_text(encoding="utf-8"))
        for file in EXAMPLE.glob("*.svg"):
            (self.base / file.name).write_bytes(file.read_bytes())

    def make(self):
        self.source.write_text(json.dumps(self.data), encoding="utf-8")
        return review.make(self.source)

    def test_rebuild_bundled_demo(self):
        doc = self.make()
        self.assertFalse(doc["needs"])
        self.assertEqual(len(doc["assets"]), 3)
        target = self.base / "review.html"
        review.build(doc, target)
        self.assertEqual(target.read_text(encoding="utf-8"),
                         (EXAMPLE / "demo.html").read_text(encoding="utf-8"))

    def test_missing_image_and_reuse(self):
        shot = self.data["shots"][1]
        del shot["image"]
        self.assertTrue(self.make()["needs"])
        shot["reuse"] = "01.1"
        doc = self.make()
        self.assertFalse(doc["needs"])
        self.assertEqual(doc["shots"][1]["image"], doc["shots"][0]["image"])

    def test_path_must_stay_in_project(self):
        (self.base.parent / "outside.svg").write_text("<svg/>", encoding="utf-8")
        self.data["shots"][0]["image"] = "../outside.svg"
        with self.assertRaises(ValueError):
            self.make()

    def test_overlapping_timecodes(self):
        self.data["shots"][1]["start"] = 0.5
        with self.assertRaises(ValueError):
            self.make()

    def test_script_text_is_data(self):
        self.data["title"] = "</script><script>alert(1)</script>"
        page = self.base / "example.html"
        review.build(self.make(), page)
        self.assertNotIn(self.data["title"], page.read_text(encoding="utf-8"))

    def test_feedback_round_trip_and_stale_version(self):
        doc = self.make()
        role, origin = doc["shots"][1]["lines"][0]
        edit = dict(role=role, origin=origin, text="今天不用浇。")
        feedback = {"stamp": doc["stamp"], "edits": {"02.1 / 1": edit}}
        original = self.source.read_bytes()
        with contextlib.redirect_stdout(io.StringIO()) as result:
            review.inspect(doc, feedback)
        self.assertIn(edit["text"], result.getvalue())
        self.assertEqual(original, self.source.read_bytes())
        edit["origin"] = "旧台词"
        with self.assertRaises(ValueError):
            review.inspect(doc, feedback)
        edit["origin"] = origin
        self.data["version"] = "v2"
        with self.assertRaises(ValueError):
            review.inspect(self.make(), feedback)

    def test_voice_is_packed_and_choice_is_checked(self):
        self.data["silent"] = False
        (self.base / "test.pcm").write_bytes(b"\0\0" * 4800)
        voice = dict(id="A", label="静音测试", text="测试",
                     audio="test.pcm", encoding="s16le-48000-mono")
        self.data["roles"].append(dict(name="旁白", look="画外音",
                                       offscreen=True, voices=[voice], pick="A"))
        doc = self.make()
        ref = doc["roles"][1]["voices"][0]["audio"]
        self.assertTrue(doc["assets"][ref].startswith("data:audio/wav;base64,"))
        with self.assertRaises(ValueError):
            review.inspect(doc, {"stamp": doc["stamp"], "choices": {"旁白": "B"}})


if __name__ == "__main__":
    unittest.main()
