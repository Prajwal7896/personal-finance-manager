import tempfile
import unittest
from pathlib import Path
from src.expense import Expense
from src.file_manager import FileManager

class FileManagerTests(unittest.TestCase):
    def test_save_and_load(self):
        with tempfile.TemporaryDirectory() as folder:
            manager = FileManager(Path(folder) / "expenses.csv")
            manager.add(Expense("50", "Food", "2026-12-12", "Tea"))
            loaded = manager.load()
            self.assertEqual(len(loaded), 1)
            self.assertEqual(loaded[0].description, "Tea")

if __name__ == "__main__":
    unittest.main()
