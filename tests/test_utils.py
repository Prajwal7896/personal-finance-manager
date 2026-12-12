import unittest
from src.expense import validate_category

class UtilsTests(unittest.TestCase):
    def test_category_title_case(self):
        self.assertEqual(validate_category("transport"), "Transport")

if __name__ == "__main__":
    unittest.main()
