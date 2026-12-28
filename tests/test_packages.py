"""Check the files people actually download, with no third-party dependencies."""
import struct
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from zipfile import ZipFile

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import package_skills as packages


class PackageTest(unittest.TestCase):
    def test_downloads_match_source(self):
        for filename, doubao in packages.TARGETS.items():
            with self.subTest(filename=filename), ZipFile(ROOT / "packages" / filename) as z:
                expected = packages.files(doubao)
                self.assertCountEqual(z.namelist(), list(expected))
                for name, data in expected.items():
                    self.assertEqual(z.read(name), data, name)
                self.assertIsNone(z.testzip())
                self.assertEqual(z.read("LICENSE"), (ROOT / "LICENSE").read_bytes())

    def test_doubao_details(self):
        with ZipFile(ROOT / "packages/video-director-doubao.zip") as z:
            header, body = z.read("SKILL.md").decode().split("\n---\n", 1)
            self.assertEqual(body, (ROOT / "SKILL.md").read_text(encoding="utf-8").split("\n---\n", 1)[1])
            self.assertIn('name: video-director\n', header)
            self.assertIn('icon: "./assets/icon.png"', header)
            icon = z.read("assets/icon.png")
            self.assertEqual(icon[:8], b"\x89PNG\r\n\x1a\n")
            self.assertEqual(struct.unpack(">II", icon[16:24]), (512, 512))
            self.assertLessEqual(len(icon), 500_000)
            self.assertLessEqual(len(z.infolist()), 1024)
            self.assertLessEqual(max(i.file_size for i in z.infolist()), 2_000_000)
            self.assertLessEqual(sum(i.file_size for i in z.infolist()), 16_000_000)
            self.assertLessEqual(Path(z.filename).stat().st_size, 16_000_000)

    def test_review_runs_from_download_alone(self):
        for filename in packages.TARGETS:
            with self.subTest(filename=filename), tempfile.TemporaryDirectory() as tmp:
                folder = Path(tmp) / "video-director"
                with ZipFile(ROOT / "packages" / filename) as z:
                    self.assertCountEqual(z.namelist(), list(packages.files(packages.TARGETS[filename])))
                    z.extractall(folder)
                example = folder / "examples/planter"
                out = Path(tmp) / "review.html"
                subprocess.run([sys.executable, "-I", str(folder / "scripts/review.py"),
                                str(example / "review.json"), "-o", str(out)],
                               cwd=tmp, check=True, capture_output=True)
                self.assertEqual(out.read_bytes(), (example / "demo.html").read_bytes())


if __name__ == "__main__":
    unittest.main()
