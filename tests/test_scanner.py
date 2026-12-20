import tempfile
import unittest
from pathlib import Path

from framepilot.scanner import classify_file, find_duplicates, scan_directory


class ScannerTests(unittest.TestCase):
    def test_classifies_extensions_case_insensitively(self):
        self.assertEqual(classify_file(Path("clip.MP4")), "video")
        self.assertEqual(classify_file(Path("song.wav")), "audio")
        self.assertEqual(classify_file(Path("still.PNG")), "image")
        self.assertEqual(classify_file(Path("notes.txt")), "other")

    def test_inventory_and_totals(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "clip.mp4").write_bytes(b"video")
            (root / "song.wav").write_bytes(b"audio")
            result = scan_directory(root)
            self.assertEqual(result["file_count"], 2)
            self.assertEqual(result["total_size_bytes"], 10)
            self.assertEqual(result["counts_by_category"]["video"], 1)

    def test_exact_duplicate_detection(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "a.mov").write_bytes(b"same")
            (root / "b.mov").write_bytes(b"same")
            (root / "c.mov").write_bytes(b"different")
            result = scan_directory(root, include_hashes=True)
            groups = find_duplicates(result["files"])
            self.assertEqual(len(groups), 1)
            self.assertEqual(set(groups[0]), {"a.mov", "b.mov"})

    def test_missing_directory_raises(self):
        with self.assertRaises(FileNotFoundError):
            scan_directory(Path("/definitely/not/a/real/framepilot-folder"))


if __name__ == "__main__":
    unittest.main()
