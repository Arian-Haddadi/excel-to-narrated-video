"""Offline regression checks using synthetic inputs."""
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest
import zipfile

from openpyxl import Workbook
from scripts.check_numbers import check, deck_texts, parse_numbers
from scripts.sync_plan import scene_tables
from scripts.tts_prep import parse_slides

SCRIPTS = Path(__file__).resolve().parent / "scripts"


class WorkflowTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name) / "Report project"

    def cli(self, name, *args, code=0):
        result = subprocess.run([sys.executable, "-B", str(SCRIPTS / name), self.root, *args],
                                capture_output=True)
        self.assertEqual(result.returncode, code, result.stderr)

    def create(self, *options):
        self.cli("new_project.py", "--name", "Example", "--year", "2026", *options)

    def test_english_and_preserved_edits(self):
        self.create("--language", "en")
        guide = self.root / "PROJECT.md"
        self.assertIn("Example · 2026", guide.read_text(encoding="utf8"))
        self.assertEqual(len(list(self.root.glob("*.md"))), 6)
        guide.write_text("edited", encoding="utf8")
        self.create("--language", "en")
        self.assertEqual(guide.read_text(encoding="utf8"), "edited")

    def test_default_persian(self):
        self.create()
        self.assertIn("مجمع", (self.root / "PROJECT.md").read_text(encoding="utf8"))

    def test_number_check(self):
        self.create()
        book = Workbook()
        book.active["A1"] = 240
        book.save(self.root / "input.xlsx")
        script = self.root / "draft.md"
        script.write_text("۲۴۰ and 987", encoding="utf8")
        rows, missing = check(self.root / "input.xlsx", script)
        self.assertEqual(missing, 1)
        self.assertEqual(rows[0][2:], ("Sheet!A1", "exact"))
        self.assertEqual(parse_numbers("١٬٢٣٤٫٥")[0][1], 1234.5)

    def test_scene_table(self):
        self.create()
        file = self.root / "script.md"
        file.write_text("### Slide 1\nHello.\n| Sentence | Show | Highlight |\n"
                        "| --- | --- | --- |\n| 1 | Chart | Label |\n", encoding="utf8")
        self.assertEqual(scene_tables(file), {1: [["Chart", "Label"]]})
        self.assertEqual(parse_slides(file)[0]["lines"], ["Hello."])

    def test_slide_and_chart_extraction(self):
        self.create()
        deck = self.root / "fixture.pptx"
        with zipfile.ZipFile(deck, "w") as archive:
            archive.writestr("ppt/slides/slide1.xml", "<a:t>Orders 240</a:t>")
            archive.writestr("ppt/slides/_rels/slide1.xml.rels",
                             '<Relationship Target="../charts/chart1.xml"/>')
            archive.writestr("ppt/charts/chart1.xml", "<c:v>120</c:v>")
        self.assertEqual(list(deck_texts(deck)), [
            ("slide 1", "Orders 240"), ("slide 1 (chart1.xml)", "120")])
        deck.rename(self.root / "reviewed.pptx")

    def test_no_input(self):
        self.create()
        self.cli("sync_plan.py", code=2)
        self.assertFalse((self.root / "4-audio/sync.md").exists())

    def test_missing_audio(self):
        self.create()
        tts = self.root / "3-script/tts"
        tts.mkdir()
        (tts / "slide-01.txt").write_text("Hello.", encoding="utf8")
        self.cli("sync_plan.py", code=1)

    @unittest.skipUnless(shutil.which("ffmpeg") and shutil.which("ffprobe"), "needs FFmpeg")
    def test_timing_reports(self):
        self.create("--language", "en")
        tts = self.root / "3-script/tts"
        tts.mkdir()
        (tts / "slide-01.txt").write_text("Hello.", encoding="utf8")
        audio = self.root / "4-audio"
        subprocess.run(["ffmpeg", "-v", "error", "-f", "lavfi", "-i",
                        "sine=frequency=440:duration=1", str(audio / "slide-01.mp3")], check=True)
        self.cli("sync_plan.py", "--language", "en")
        self.assertIn("Hello.", (audio / "sync.md").read_text(encoding="utf8"))
        self.assertIn("Advance (s)", (audio / "timings.md").read_text(encoding="utf8"))
        self.cli("sync_plan.py")
        self.assertIn("پیشروی", (audio / "timings.md").read_text(encoding="utf8"))


if __name__ == "__main__":
    unittest.main()
