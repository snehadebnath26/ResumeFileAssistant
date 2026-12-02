
import unittest
import tempfile
from pathlib import Path

from fs_tools import read_file, list_files, write_file, search_in_file


class TestFileTools(unittest.TestCase):

    def setUp(self):
        self.temp_dir = tempfile.TemporaryDirectory()
        self.directory = Path(self.temp_dir.name)

        self.filepath = self.directory / "resume.txt"
        self.filepath.write_text(
            "Python Java Spring Boot Python",
            encoding="utf-8"
        )

    def tearDown(self):
        self.temp_dir.cleanup()

    def test_read_file(self):
        result = read_file(str(self.filepath))
        self.assertTrue(result["success"])
        self.assertIn("Python", result["content"])

    def test_list_files(self):
        result = list_files(str(self.directory), ".txt")
        self.assertEqual(len(result), 1)
        self.assertEqual(result[0]["name"], "resume.txt")

    def test_write_file(self):
        output = self.directory / "output" / "summary.txt"
        result = write_file(str(output), "Candidate has Python experience")

        self.assertTrue(result["success"])
        self.assertTrue(output.exists())

    def test_search_in_file(self):
        result = search_in_file(str(self.filepath), "python")

        self.assertTrue(result["success"])
        self.assertEqual(result["match_count"], 2)

    def test_missing_file(self):
        result = read_file(str(self.directory / "missing.txt"))
        self.assertFalse(result["success"])


if __name__ == "__main__":
    unittest.main()

