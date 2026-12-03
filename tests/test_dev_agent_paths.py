from pathlib import Path
import tempfile
import unittest

from actions.dev_agent import _safe_project_file


class SafeProjectPathTests(unittest.TestCase):
    def test_accepts_nested_relative_path(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            result = _safe_project_file(root, "src/main.py")
            self.assertEqual(result, (root / "src" / "main.py").resolve())
            self.assertTrue(result.is_relative_to(root.resolve()))

    def test_rejects_parent_traversal(self):
        with tempfile.TemporaryDirectory() as temp:
            with self.assertRaises(ValueError):
                _safe_project_file(Path(temp), "../outside.py")

    def test_rejects_absolute_path(self):
        with tempfile.TemporaryDirectory() as temp:
            with self.assertRaises(ValueError):
                _safe_project_file(Path(temp), str(Path(temp).parent / "outside.py"))


if __name__ == "__main__":
    unittest.main()
