import sys
import tempfile
import unittest
from pathlib import Path
from PIL import Image
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from ra_diff import compare


class DiffTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.root = Path(self.temp.name)
        self.a = self.root / "a.png"
        self.b = self.root / "b.png"
        self.out = self.root / "out"
        Image.new("RGB", (2, 2), "white").save(self.a)
        Image.new("RGB", (2, 2), "white").save(self.b)

    def tearDown(self):
        self.temp.cleanup()

    def test_identical(self):
        r = compare(self.a, self.b, self.out)
        self.assertEqual(r["exact_match_percent"], 100)
        self.assertEqual(r["mean_absolute_error_rgb_0_255"], 0)
        self.assertEqual(len(list(self.out.iterdir())), 4)
        with Image.open(self.out / "comparison.png") as im:
            self.assertEqual(im.size, (4, 2))

    def test_one_changed_pixel(self):
        with Image.open(self.b) as im:
            changed = im.copy()
        changed.putpixel((0, 0), (245, 255, 255))
        changed.save(self.b)
        r = compare(self.a, self.b, self.out, 8)
        self.assertEqual(r["exact_match_percent"], 75)
        self.assertEqual(r["threshold_match_percent"], 75)
        self.assertAlmostEqual(r["mean_absolute_error_rgb_0_255"], 10 / 12)
        with Image.open(self.out / "diff.png") as im:
            self.assertEqual(im.getpixel((0, 0)), (40, 0, 0))
            self.assertEqual(im.getpixel((1, 1)), (0, 0, 0))

    def test_threshold_inclusive(self):
        Image.new("RGB", (2, 2), (247, 255, 255)).save(self.b)
        r = compare(self.a, self.b, self.out, 8)
        self.assertEqual(r["exact_match_percent"], 0)
        self.assertEqual(r["threshold_match_percent"], 100)

    def test_transparency(self):
        Image.new("RGBA", (2, 2), (10, 20, 30, 0)).save(self.b)
        self.assertEqual(compare(self.a, self.b, self.out)["exact_match_percent"], 100)

    def test_size_mismatch(self):
        Image.new("RGB", (3, 2), "white").save(self.b)
        with self.assertRaises(ValueError):
            compare(self.a, self.b, self.out)
        self.assertFalse(self.out.exists())

    def test_output_exists(self):
        self.out.mkdir()
        with self.assertRaises(FileExistsError):
            compare(self.a, self.b, self.out)

    def test_invalid_threshold(self):
        with self.assertRaises(ValueError):
            compare(self.a, self.b, self.out, -1)
        self.assertFalse(self.out.exists())

    def test_animated_input(self):
        self.b = self.root / "animation.png"
        frames = [Image.new("RGB", (2, 2), c) for c in ("red", "blue")]
        frames[0].save(self.b, save_all=True, append_images=frames[1:], duration=100, loop=0)
        with self.assertRaises(ValueError):
            compare(self.a, self.b, self.out)
        self.assertFalse(self.out.exists())


if __name__ == "__main__":
    unittest.main()
