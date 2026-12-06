import json
import sys
import tempfile
import unittest
from pathlib import Path
from PIL import Image, ImageDraw
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from ra_advanced import doctor, diff, vision, motion, lighthouse_report


class AdvancedTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.root = Path(self.temp.name)
        self.a = self.root / "a.png"
        self.b = self.root / "b.png"
        a = Image.new("RGB", (80, 60), "white")
        a.save(self.a)
        ImageDraw.Draw(a).rectangle((5, 5, 25, 25), fill="black")
        a.save(self.b)

    def tearDown(self):
        self.temp.cleanup()

    def test_doctor(self):
        self.assertTrue(doctor()["vendored_pixelmatch"])

    def test_diff(self):
        out = self.root / "result"
        r = diff(self.a, self.b, out)
        self.assertEqual(r["pixelmatch"]["status"], "PASS")
        self.assertEqual(r["pixelmatch"]["different_pixels"], 441)
        self.assertEqual(json.loads((out / "report.json").read_text())["different_pixels"], 441)
        if r["ssim"]["status"] == "PASS":
            self.assertLess(r["ssim"]["score"], 1)
        self.assertTrue((out / "pixelmatch.png").is_file())

    def test_identical(self):
        r = diff(self.a, self.a, self.root / "result")
        self.assertEqual(r["pixelmatch"]["different_pixels"], 0)
        if r["ssim"]["status"] == "PASS":
            self.assertAlmostEqual(r["ssim"]["score"], 1)

    def test_invalid_yiq(self):
        out = self.root / "result"
        with self.assertRaises(ValueError):
            diff(self.a, self.b, out, yiq=2)
        self.assertFalse(out.exists())

    def test_vision(self):
        out = self.root / "vision"
        r = vision(self.b, out)
        self.assertEqual(r["analysis_size"], [80, 60])
        self.assertEqual(r["dominant_colors"][0]["rgb"], [255, 255, 255])
        self.assertTrue((out / "edges.png").is_file())

    def test_motion_rejects_non_video(self):
        with self.assertRaises(ValueError):
            motion(self.a, self.root / "frames")

    def test_lighthouse_import(self):
        source = self.root / "lighthouse.json"
        source.write_text(json.dumps({"lighthouseVersion":"test", "categories":{"performance":{"score":0.9}}, "audits":{}}))
        self.assertEqual(lighthouse_report(source)["categories"]["performance"], 0.9)

    def test_lighthouse_rejects_invalid(self):
        source = self.root / "invalid.json"
        source.write_text("{}")
        with self.assertRaises(ValueError):
            lighthouse_report(source)


if __name__ == "__main__":
    unittest.main()
