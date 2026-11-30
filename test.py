import hashlib
import unittest
from unittest.mock import patch
from pathlib import Path
from tempfile import TemporaryDirectory
from hash_files import hash_file


class TestHashFile(unittest.TestCase):

    def setUp(self):
        self.temp = TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.path = Path(self.temp.name) / "sample.txt"
        self.path.write_bytes(b"Hello World")

    def test_deterministic(self):
        self.assertEqual(hash_file(self.path), hash_file(self.path))

    def test_correct_hash(self):
        expected = hashlib.sha256(b"Hello World").hexdigest()
        self.assertEqual(hash_file(self.path), expected)

    def test_modified_file(self):
        original = hash_file(self.path)
        self.path.write_bytes(b"Hello World!")
        self.assertNotEqual(original, hash_file(self.path))

    def test_missing_file(self):
        self.assertIsNone(hash_file(self.path.parent / "missing.txt"))

    def test_permission_error(self):
        with patch("builtins.open", side_effect=PermissionError):
            self.assertIsNone(hash_file(self.path))

    def test_empty_file(self):
        self.path.write_bytes(b"")
        expected = hashlib.sha256(b"").hexdigest()
        self.assertEqual(hash_file(self.path), expected)

    def test_multiple_chunks(self):
        data = b"A" * 10000
        self.path.write_bytes(data)
        expected = hashlib.sha256(data).hexdigest()
        self.assertEqual(hash_file(self.path), expected)


if __name__ == "__main__":
    unittest.main()