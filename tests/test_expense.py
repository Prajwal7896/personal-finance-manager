import unittest
from decimal import Decimal
from src.expense import Expense, validate_amount, validate_date

class ExpenseTests(unittest.TestCase):
    def test_valid_expense(self):
        item = Expense("125.50", "food", "2026-12-12", "Lunch")
        self.assertEqual(item.amount, Decimal("125.50"))
        self.assertEqual(item.category, "Food")

    def test_invalid_amount(self):
        for value in ("abc", "0", "-10"):
            with self.subTest(value=value), self.assertRaises(ValueError):
                validate_amount(value)

    def test_invalid_date(self):
        with self.assertRaises(ValueError):
            validate_date("12/12/2026")

if __name__ == "__main__":
    unittest.main()
